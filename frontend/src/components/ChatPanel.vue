<template>
  <div class="chat-panel" :class="{ fullscreen: isFullscreen }">
    <!-- Header -->
    <div class="chat-header">
      <div class="chat-header-left">
        <span class="chat-avatar">🤖</span>
        <div>
          <div class="chat-title">小码 AI 辅导</div>
          <div class="chat-subtitle">有不懂的直接问我，用最简单的语言解释！</div>
        </div>
      </div>
      <div class="chat-header-right">
        <select v-if="hasConfig" v-model="currentModel" class="model-select" title="选择模型">
          <template v-for="group in modelGroups" :key="group.label">
            <optgroup :label="group.label">
              <option v-for="m in group.models" :key="m.value" :value="m.value">{{ m.label }}</option>
            </optgroup>
          </template>
        </select>
        <button
          class="fullscreen-btn"
          :title="isFullscreen ? '退出全屏' : '全屏查看'"
          @click="toggleFullscreen"
        >{{ isFullscreen ? '🗕' : '⛶' }}</button>
        <button v-if="messages.length > 0" class="clear-btn" @click="clearMessages" title="清空对话">🗑</button>
      </div>
    </div>

    <!-- 未配置 API -->
    <div v-if="!hasConfig" class="chat-no-config">
      <div class="no-config-icon">🔑</div>
      <p class="no-config-title">还没配置 AI 接口</p>
      <p class="no-config-hint">配置 API Key 后即可和 AI 实时对话解题</p>
      <RouterLink to="/settings" class="btn-go-settings">⚙️ 前往配置</RouterLink>
    </div>

    <template v-else>
      <!-- 快捷问题 -->
      <div class="quick-questions">
        <button
          v-for="q in quickQuestions"
          :key="q.text"
          class="quick-btn"
          :disabled="isLoading"
          @click="sendMessage(q.text)"
        >{{ q.icon }} {{ q.text }}</button>
      </div>

      <!-- 消息区域 -->
      <div class="chat-messages" ref="messagesRef">
        <!-- 欢迎语 -->
        <div v-if="messages.length === 0" class="chat-welcome">
          <div class="welcome-bubble">
            <p>👋 你好！我是小码，你的 AI 刷题助手。</p>
            <p>遇到任何不懂的地方，直接问我！我会用最通俗的方式解释。</p>
            <p class="welcome-hint">可以问我：「这道题到底在说什么？」「为什么要这样做？」「代码第3行是什么意思？」</p>
          </div>
        </div>

        <!-- 对话消息 -->
        <div
          v-for="(msg, idx) in messages"
          :key="idx"
          class="chat-message"
          :class="msg.role"
        >
          <div class="msg-avatar">{{ msg.role === 'user' ? '👤' : '🤖' }}</div>
          <div class="msg-bubble">
            <div class="msg-content" v-html="renderMd(msg.content)"></div>
          </div>
        </div>

        <!-- 流式输出中 -->
        <div v-if="streamingContent" class="chat-message assistant">
          <div class="msg-avatar">🤖</div>
          <div class="msg-bubble">
            <div class="msg-content" v-html="renderMd(streamingContent)"></div>
            <span class="cursor-blink">▋</span>
          </div>
        </div>

        <!-- 等待动画 -->
        <div v-if="isLoading && !streamingContent" class="chat-message assistant">
          <div class="msg-avatar">🤖</div>
          <div class="msg-bubble">
            <div class="typing-dots">
              <span></span><span></span><span></span>
            </div>
          </div>
        </div>
      </div>

      <!-- 输入区 -->
      <div class="chat-input-area">
        <textarea
          v-model="inputText"
          class="chat-input"
          placeholder="问我任何关于这道题的问题… (Enter 发送，Shift+Enter 换行)"
          rows="2"
          :disabled="isLoading"
          @keydown.enter.exact.prevent="handleSend"
        ></textarea>
        <button
          class="chat-send-btn"
          :disabled="isLoading || !inputText.trim()"
          @click="handleSend"
        >
          <span v-if="isLoading">⏳</span>
          <span v-else>发送</span>
        </button>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, watch, onMounted, onBeforeUnmount } from 'vue'
import { RouterLink } from 'vue-router'
import { marked } from 'marked'
import hljs from 'highlight.js'

const props = defineProps({
  problem: { type: Object, default: null },
  userCode: { type: String, default: '' }
})

// ── AI 配置（从 localStorage 读取） ──────────────────────────────
const apiKey = computed(() => localStorage.getItem('ai_api_key') || '')
const apiBase = computed(() => localStorage.getItem('ai_api_base') || 'https://api.openai.com/v1')
const apiModel = computed(() => localStorage.getItem('ai_model') || 'gpt-4o')
const hasConfig = computed(() => !!apiKey.value)

// ── 模型选择 ──────────────────────────────────────────────────────
const currentModel = ref(localStorage.getItem('ai_model') || 'gpt-4o')

const modelGroups = computed(() => {
  const base = apiBase.value
  if (base.includes('inference.ai.azure.com')) {
    return [{
      label: '🐙 GitHub Models（免费）',
      models: [
        { value: 'gpt-4o',                      label: 'GPT-4o（推荐）' },
        { value: 'gpt-4o-mini',                 label: 'GPT-4o Mini（更快）' },
        { value: 'o3-mini',                     label: 'o3-mini（推理）' },
        { value: 'o1-mini',                     label: 'o1-mini（推理）' },
        { value: 'claude-3-7-sonnet-20250219',  label: 'Claude 3.7 Sonnet' },
        { value: 'claude-3-5-sonnet-20241022',  label: 'Claude 3.5 Sonnet' },
        { value: 'claude-3-5-haiku-20241022',   label: 'Claude 3.5 Haiku（快）' },
        { value: 'Llama-3.3-70B-Instruct',      label: 'Llama 3.3 70B（Meta）' },
        { value: 'DeepSeek-R1',                 label: 'DeepSeek R1（推理）' },
        { value: 'DeepSeek-V3',                 label: 'DeepSeek V3' },
        { value: 'Phi-4',                       label: 'Phi-4（微软）' },
        { value: 'Mistral-large-2411',          label: 'Mistral Large' },
      ]
    }]
  } else if (base.includes('anthropic.com')) {
    return [{
      label: '✴️ Anthropic Claude',
      models: [
        { value: 'claude-opus-4-5',               label: 'Claude Opus 4.5（最强）' },
        { value: 'claude-sonnet-4-5',             label: 'Claude Sonnet 4.5（推荐）' },
        { value: 'claude-haiku-4-5',              label: 'Claude Haiku 4.5（最快）' },
        { value: 'claude-3-7-sonnet-20250219',    label: 'Claude 3.7 Sonnet' },
        { value: 'claude-3-5-sonnet-20241022',    label: 'Claude 3.5 Sonnet' },
        { value: 'claude-3-5-haiku-20241022',     label: 'Claude 3.5 Haiku' },
      ]
    }]
  } else if (base.includes('deepseek.com')) {
    return [{
      label: '🌊 DeepSeek',
      models: [
        { value: 'deepseek-chat',      label: 'DeepSeek Chat（V3）' },
        { value: 'deepseek-reasoner',  label: 'DeepSeek Reasoner（R1）' },
      ]
    }]
  } else if (base.includes('dashscope')) {
    return [{
      label: '☁️ 通义千问',
      models: [
        { value: 'qwen-max',   label: 'Qwen Max（最强）' },
        { value: 'qwen-plus',  label: 'Qwen Plus（均衡）' },
        { value: 'qwen-turbo', label: 'Qwen Turbo（最快）' },
      ]
    }]
  } else if (base.includes('openai.com')) {
    return [{
      label: '✨ OpenAI',
      models: [
        { value: 'gpt-4o',      label: 'GPT-4o' },
        { value: 'gpt-4o-mini', label: 'GPT-4o Mini' },
        { value: 'o3-mini',     label: 'o3-mini（推理）' },
        { value: 'o1',          label: 'o1（推理）' },
      ]
    }]
  } else if (base.includes('localhost')) {
    return [{
      label: '📦 本地 Ollama',
      models: [
        { value: 'llama3',         label: 'Llama 3' },
        { value: 'llama3.1',       label: 'Llama 3.1' },
        { value: 'deepseek-r1',    label: 'DeepSeek R1' },
        { value: 'qwen2.5',        label: 'Qwen 2.5' },
        { value: 'mistral',        label: 'Mistral' },
        { value: currentModel.value, label: currentModel.value + '（自定义）' },
      ]
    }]
  } else {
    return [{
      label: '模型',
      models: [{ value: currentModel.value, label: currentModel.value }]
    }]
  }
})

// ── 聊天状态 ──────────────────────────────────────────────────────
const messages = ref([])
const inputText = ref('')
const isLoading = ref(false)
const streamingContent = ref('')
const messagesRef = ref(null)
const isFullscreen = ref(false)

// ── 快捷问题 ──────────────────────────────────────────────────────
const quickQuestions = [
  { icon: '🌱', text: '用最简单的话解释这道题' },
  { icon: '🗺️', text: '一步一步给我讲解题思路' },
  { icon: '💡', text: '为什么要用这种方法？' },
  { icon: '🔍', text: '逐行解释我的代码' },
  { icon: '🐛', text: '帮我找找代码哪里有问题' },
  { icon: '🎯', text: '举个具体的例子说明' },
]

// ── Markdown 渲染 ─────────────────────────────────────────────────
marked.setOptions({
  highlight(code, lang) {
    if (lang && hljs.getLanguage(lang)) {
      return hljs.highlight(code, { language: lang }).value
    }
    return hljs.highlightAuto(code).value
  },
  breaks: true,
  gfm: true,
})

function renderMd(text) {
  if (!text) return ''
  try {
    return marked.parse(text)
  } catch {
    return text.replace(/\n/g, '<br>')
  }
}

// ── 滚动到底部 ────────────────────────────────────────────────────
function scrollToBottom() {
  nextTick(() => {
    if (messagesRef.value) {
      messagesRef.value.scrollTop = messagesRef.value.scrollHeight
    }
  })
}

// ── 清空对话 ──────────────────────────────────────────────────────
function clearMessages() {
  messages.value = []
  streamingContent.value = ''
}

function syncBodyScrollLock(enabled) {
  document.body.classList.toggle('chat-fullscreen-open', enabled)
}

function toggleFullscreen() {
  isFullscreen.value = !isFullscreen.value
}

function handleKeydown(event) {
  if (event.key === 'Escape' && isFullscreen.value) {
    isFullscreen.value = false
  }
}

// ── 发送消息 ──────────────────────────────────────────────────────
function handleSend() {
  const text = inputText.value.trim()
  if (!text || isLoading.value) return
  inputText.value = ''
  sendMessage(text)
}

async function sendMessage(text) {
  messages.value.push({ role: 'user', content: text })
  isLoading.value = true
  streamingContent.value = ''
  scrollToBottom()

  try {
    const response = await fetch('/api/chat/message', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        messages: messages.value,
        problem: props.problem,
        user_code: props.userCode,
        api_key: apiKey.value,
        api_base: apiBase.value,
        model: currentModel.value,
      }),
    })

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`)
    }

    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''

    while (true) {
      const { done, value } = await reader.read()
      if (done) break

      buffer += decoder.decode(value, { stream: true })
      const lines = buffer.split('\n')
      buffer = lines.pop() // 保留未完成的行

      for (const line of lines) {
        if (!line.startsWith('data: ')) continue
        const data = line.slice(6).trim()
        if (data === '[DONE]') {
          if (streamingContent.value) {
            messages.value.push({ role: 'assistant', content: streamingContent.value })
            streamingContent.value = ''
          }
          break
        }
        try {
          const chunk = JSON.parse(data)
          if (chunk.error) {
            messages.value.push({ role: 'assistant', content: `❌ **错误**：${chunk.error}` })
            streamingContent.value = ''
            break
          }
          if (chunk.content) {
            streamingContent.value += chunk.content
            scrollToBottom()
          }
        } catch {
          // ignore malformed chunks
        }
      }
    }
  } catch (e) {
    messages.value.push({ role: 'assistant', content: `❌ **网络错误**：${e.message}` })
  } finally {
    isLoading.value = false
    // 如果流未正常结束，将流式内容转为消息
    if (streamingContent.value) {
      messages.value.push({ role: 'assistant', content: streamingContent.value })
      streamingContent.value = ''
    }
    scrollToBottom()
  }
}

watch(isFullscreen, (value) => {
  syncBodyScrollLock(value)
  if (value) scrollToBottom()
})

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown)
  syncBodyScrollLock(false)
})
</script>

<style scoped>
.chat-panel {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: var(--bg2);
  border-radius: var(--radius);
  overflow: hidden;
  border: 1px solid var(--border);
}

.chat-panel.fullscreen {
  position: fixed;
  inset: 0;
  z-index: 1000;
  height: 100vh;
  border: none;
  border-radius: 0;
  box-shadow: none;
}

:global(body.chat-fullscreen-open) {
  overflow: hidden;
}

/* Header */
.chat-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 16px;
  background: linear-gradient(135deg, rgba(88,166,255,0.12), rgba(163,113,247,0.12));
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
}
.chat-header-left { display: flex; align-items: center; gap: 10px; }
.chat-header-right { display: flex; align-items: center; gap: 8px; }
.chat-avatar { font-size: 28px; }
.chat-title { font-size: 15px; font-weight: 700; color: var(--text); }
.chat-subtitle { font-size: 12px; color: var(--text2); margin-top: 2px; }
.model-select {
  background: var(--bg3);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 5px 28px 5px 10px;
  color: var(--text);
  font-size: 12px;
  cursor: pointer;
  appearance: none;
  -webkit-appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M0 0l5 6 5-6z' fill='%238b949e'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 8px center;
  max-width: 180px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: border-color 0.2s;
}
.model-select:hover { border-color: var(--accent); }
.model-select:focus { outline: none; border-color: var(--accent); }
.model-select option { background: var(--bg2); color: var(--text); }
.fullscreen-btn,
.clear-btn {
  background: none;
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 4px 8px;
  color: var(--text2);
  cursor: pointer;
  font-size: 14px;
  transition: all 0.15s;
}
.fullscreen-btn:hover { color: var(--accent); border-color: var(--accent); }
.clear-btn:hover { color: var(--red, #f85149); border-color: var(--red, #f85149); }

/* No config */
.chat-no-config {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 32px;
  text-align: center;
}
.no-config-icon { font-size: 48px; }
.no-config-title { font-size: 16px; font-weight: 600; color: var(--text); }
.no-config-hint { font-size: 13px; color: var(--text2); line-height: 1.6; }
.btn-go-settings {
  display: inline-block;
  padding: 8px 20px;
  background: var(--accent);
  color: #fff;
  border-radius: 8px;
  text-decoration: none;
  font-size: 14px;
  font-weight: 600;
  margin-top: 4px;
  transition: opacity 0.15s;
}
.btn-go-settings:hover { opacity: 0.85; }

/* Quick questions */
.quick-questions {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  padding: 10px 12px;
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
}
.quick-btn {
  padding: 5px 10px;
  background: var(--bg3);
  border: 1px solid var(--border);
  border-radius: 20px;
  color: var(--text2);
  font-size: 12px;
  cursor: pointer;
  transition: all 0.15s;
  white-space: nowrap;
}
.quick-btn:hover:not(:disabled) {
  background: rgba(88,166,255,0.15);
  border-color: var(--accent);
  color: var(--accent);
}
.quick-btn:disabled { opacity: 0.4; cursor: not-allowed; }

/* Messages area */
.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 16px 12px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  scroll-behavior: smooth;
}

/* Welcome */
.chat-welcome { display: flex; justify-content: flex-start; }
.welcome-bubble {
  background: rgba(88,166,255,0.08);
  border: 1px solid rgba(88,166,255,0.2);
  border-radius: 12px 12px 12px 0;
  padding: 14px 16px;
  max-width: 90%;
  font-size: 14px;
  line-height: 1.7;
  color: var(--text);
}
.welcome-bubble p { margin: 0 0 6px; }
.welcome-bubble p:last-child { margin-bottom: 0; }
.welcome-hint { color: var(--text2); font-size: 13px; font-style: italic; }

/* Message */
.chat-message {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}
.chat-message.user {
  flex-direction: row-reverse;
}
.msg-avatar {
  font-size: 20px;
  line-height: 1;
  flex-shrink: 0;
  margin-top: 2px;
}
.msg-bubble {
  max-width: 85%;
  position: relative;
}
.chat-message.user .msg-bubble {
  background: var(--accent);
  border-radius: 12px 12px 0 12px;
  padding: 10px 14px;
}
.chat-message.assistant .msg-bubble {
  background: var(--bg3);
  border: 1px solid var(--border);
  border-radius: 12px 12px 12px 0;
  padding: 10px 14px;
}
.msg-content {
  font-size: 14px;
  line-height: 1.7;
  color: var(--text);
  word-break: break-word;
}
.chat-message.user .msg-content { color: #fff; }

/* Markdown styles inside chat */
.msg-content :deep(p) { margin: 0 0 8px; }
.msg-content :deep(p:last-child) { margin-bottom: 0; }
.msg-content :deep(code) {
  background: rgba(0,0,0,0.3);
  border-radius: 4px;
  padding: 1px 5px;
  font-family: monospace;
  font-size: 13px;
}
.msg-content :deep(pre) {
  background: #0d1117;
  border-radius: 8px;
  padding: 12px;
  overflow-x: auto;
  margin: 8px 0;
  border: 1px solid var(--border);
}
.msg-content :deep(pre code) {
  background: none;
  padding: 0;
  font-size: 13px;
  line-height: 1.5;
}
.msg-content :deep(ul), .msg-content :deep(ol) {
  padding-left: 20px;
  margin: 6px 0;
}
.msg-content :deep(li) { margin: 3px 0; }
.msg-content :deep(strong) { color: var(--accent); }
.msg-content :deep(blockquote) {
  border-left: 3px solid var(--accent);
  padding-left: 12px;
  color: var(--text2);
  margin: 8px 0;
}
.chat-message.user .msg-content :deep(code) { background: rgba(255,255,255,0.2); }

.cursor-blink {
  display: inline-block;
  color: var(--accent);
  animation: blink 0.8s step-end infinite;
  margin-left: 2px;
}
@keyframes blink { 0%,100% { opacity: 1; } 50% { opacity: 0; } }

/* Typing dots */
.typing-dots {
  display: flex;
  gap: 5px;
  padding: 4px 2px;
  align-items: center;
}
.typing-dots span {
  width: 7px;
  height: 7px;
  background: var(--accent);
  border-radius: 50%;
  animation: bounce 1.2s infinite;
  opacity: 0.7;
}
.typing-dots span:nth-child(2) { animation-delay: 0.2s; }
.typing-dots span:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce {
  0%,60%,100% { transform: translateY(0); }
  30% { transform: translateY(-6px); }
}

/* Input area */
.chat-input-area {
  display: flex;
  gap: 8px;
  padding: 12px;
  border-top: 1px solid var(--border);
  background: var(--bg2);
  flex-shrink: 0;
}
.chat-input {
  flex: 1;
  background: var(--bg3);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 8px 12px;
  color: var(--text);
  font-size: 14px;
  resize: none;
  line-height: 1.5;
  transition: border-color 0.2s;
  font-family: inherit;
}
.chat-input:focus {
  outline: none;
  border-color: var(--accent);
}
.chat-input::placeholder { color: var(--text3); }
.chat-send-btn {
  padding: 0 18px;
  background: var(--accent);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.15s;
  white-space: nowrap;
  align-self: flex-end;
  height: 36px;
}
.chat-send-btn:hover:not(:disabled) { opacity: 0.85; }
.chat-send-btn:disabled { opacity: 0.4; cursor: not-allowed; }

@media (max-width: 768px) {
  .chat-header {
    align-items: flex-start;
    gap: 12px;
  }

  .chat-header-right {
    flex-wrap: wrap;
    justify-content: flex-end;
  }

  .model-select {
    max-width: 140px;
  }

  .chat-panel.fullscreen {
    height: 100dvh;
  }
}
</style>
