<template>
  <div class="settings-view">
    <div class="settings-card">
      <h1>⚙️ 设置</h1>
      <p class="settings-desc">配置你的 LeetCode Cookie 才能提交代码并获取结果</p>

      <!-- 如何获取Cookie的教程 -->
      <div class="howto">
        <h3>📖 如何获取 Cookie？</h3>
        <ol>
          <li>打开 <a href="https://leetcode.com" target="_blank">leetcode.com</a> 并登录</li>
          <li>按 <kbd>F12</kbd> 打开开发者工具</li>
          <li>点击 <strong>Application</strong>（应用）标签</li>
          <li>在左侧找到 <strong>Cookies → https://leetcode.com</strong></li>
          <li>找到 <code>LEETCODE_SESSION</code> 和 <code>csrftoken</code>，复制它们的值</li>
        </ol>
      </div>

      <!-- 输入表单 -->
      <div class="settings-form">
        <div class="form-group">
          <label>LEETCODE_SESSION</label>
          <textarea
            v-model="session"
            placeholder="粘贴 LEETCODE_SESSION 的值..."
            class="cookie-input"
            rows="3"
          ></textarea>
        </div>
        <div class="form-group">
          <label>csrftoken</label>
          <input
            v-model="csrfToken"
            placeholder="粘贴 csrftoken 的值..."
            class="cookie-input"
            type="text"
          />
        </div>

        <button class="btn-save" :class="{ loading: saving }" @click="handleSave" :disabled="saving">
          <span v-if="saving">⏳ 验证中...</span>
          <span v-else>💾 保存并验证</span>
        </button>
      </div>

      <!-- 当前状态 -->
      <div class="login-status-card" :class="statusClass">
        <div v-if="store.loginStatus.isLoggedIn">
          <span class="status-icon">✅</span>
          <strong>已连接 LeetCode</strong>
          <span class="username">  {{ store.loginStatus.username }}</span>
        </div>
        <div v-else>
          <span class="status-icon">⬜</span>
          <span>未连接，请配置 Cookie</span>
        </div>
      </div>

      <div v-if="message" class="message" :class="messageType">{{ message }}</div>

      <!-- 退出 -->
      <button v-if="store.loginStatus.isLoggedIn" class="btn-logout" @click="handleLogout">
        🚪 断开连接
      </button>
    </div>

    <div class="settings-card" style="margin-top: 20px;">
      <h2>📅 每日刷题数量</h2>
      <p class="settings-desc">设置首页每天展示几道题，保存后会按新的数量重新生成当天题单。</p>

      <div class="settings-form">
        <div class="form-group">
          <label>每日题数</label>
          <input
            v-model="dailyProblemCount"
            class="cookie-input"
            type="number"
            min="1"
            max="20"
            step="1"
          />
          <div class="form-hint">支持 1 到 20 题，默认 3 题。</div>
        </div>

        <button class="btn-save" @click="saveDailySettings">
          💾 保存每日题数
        </button>
      </div>

      <div v-if="dailyMessage" class="message" :class="dailyMessageType">{{ dailyMessage }}</div>
    </div>

    <!-- AI 辅导配置 -->
    <div class="settings-card" style="margin-top: 20px;">
      <h2>🤖 AI 辅导配置</h2>
      <p class="settings-desc">配置后可在题目页使用 AI 辅导功能，支持 Claude（Anthropic）、DeepSeek、通义千问、ChatGPT、本地 Ollama 等。</p>

      <div class="ai-providers">
        <div class="provider-badge provider-github" @click="applyPreset('github')">🐙 GitHub Models（推荐⭐）</div>
        <div class="provider-badge" @click="applyPreset('claude')">✴️ Claude</div>
        <div class="provider-badge" @click="applyPreset('deepseek')">🌊 DeepSeek</div>
        <div class="provider-badge" @click="applyPreset('qwen')">☁️ 通义千问</div>
        <div class="provider-badge" @click="applyPreset('openai')">✨ OpenAI</div>
        <div class="provider-badge" @click="applyPreset('ollama')">📦 Ollama本地</div>
      </div>

      <!-- GitHub Models 教程 -->
      <div v-if="aiBase.includes('inference.ai.azure.com')" class="howto" style="margin-bottom: 16px;">
        <h3>🐙 如何获取 GitHub Models Token？</h3>
        <ol>
          <li>打开 <a href="https://github.com/settings/tokens" target="_blank">github.com/settings/tokens</a></li>
          <li>点击 <strong>Generate new token → Generate new token (classic)</strong></li>
          <li>填写名称，过期时间选 <strong>90 days</strong>，权限不用勾选任何一项</li>
          <li>点击底部 <strong>Generate token</strong>，复制以 <code>ghp_</code> 开头的 Token</li>
          <li>粘贴到下方 API Key 输入框，点击保存即可</li>
        </ol>
        <p style="color: var(--text2); font-size: 13px;">✅ 完全免费，无需信用卡，每分钟有请求限额，日常刷题足够用</p>
      </div>

      <div class="settings-form">
        <div class="form-group">
          <label>API Base URL</label>
          <input
            v-model="aiBase"
            placeholder="https://api.openai.com/v1"
            class="cookie-input"
            type="text"
          />
          <div class="form-hint">GitHub Models: https://models.inference.ai.azure.com &nbsp;|&nbsp; DeepSeek: https://api.deepseek.com/v1</div>
        </div>
        <div class="form-group">
          <label>API Key</label>
          <input
            v-model="aiKey"
            placeholder="sk-..."
            class="cookie-input"
            type="password"
          />
          <div class="form-hint">GitHub Models 用 <code>ghp_</code> 开头的 Personal Access Token &nbsp;|&nbsp; Ollama 填任意值</div>
        </div>
        <div class="form-group">
          <label>模型名称</label>
          <input
            v-model="aiModel"
            placeholder="gpt-3.5-turbo"
            class="cookie-input"
            type="text"
          />
          <div class="form-hint">GitHub Models: gpt-4o / claude-3-5-sonnet / DeepSeek-R1 &nbsp;|&nbsp; Anthropic: claude-sonnet-4-5</div>
        </div>

        <button class="btn-save" @click="saveAiConfig">
          💾 保存 AI 配置
        </button>
      </div>

      <div v-if="aiMessage" class="message" :class="aiMessageType">{{ aiMessage }}</div>

      <div v-if="aiKey" class="login-status-card status-ok" style="margin-top: 16px;">
        <span class="status-icon">✅</span>
        <strong>已配置</strong>
        <span class="username"> &nbsp;{{ aiModel }} @ {{ aiBase }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import axios from 'axios'
import { useProblemStore } from '../stores/problemStore.js'

const store = useProblemStore()
const session = ref(localStorage.getItem('session') || '')
const csrfToken = ref(localStorage.getItem('csrf_token') || '')
const saving = ref(false)
const message = ref('')
const messageType = ref('success')

// AI 配置
const aiBase = ref(localStorage.getItem('ai_api_base') || 'https://api.openai.com/v1')
const aiKey = ref(localStorage.getItem('ai_api_key') || '')
const aiModel = ref(localStorage.getItem('ai_model') || 'gpt-3.5-turbo')
const aiMessage = ref('')
const aiMessageType = ref('success')
const dailyProblemCount = ref(String(store.dailyProblemCount))
const dailyMessage = ref('')
const dailyMessageType = ref('success')

const PRESETS = {
  github:   { base: 'https://models.inference.ai.azure.com', model: 'gpt-4o' },
  claude:   { base: 'https://api.anthropic.com/v1', model: 'claude-sonnet-4-5' },
  deepseek: { base: 'https://api.deepseek.com/v1', model: 'deepseek-chat' },
  qwen:     { base: 'https://dashscope.aliyuncs.com/compatible-mode/v1', model: 'qwen-turbo' },
  openai:   { base: 'https://api.openai.com/v1', model: 'gpt-4o' },
  ollama:   { base: 'http://localhost:11434/v1', model: 'llama3' },
}

function applyPreset(name) {
  const p = PRESETS[name]
  if (p) {
    aiBase.value = p.base
    aiModel.value = p.model
  }
}

function saveDailySettings() {
  const normalized = store.setDailyProblemCount(dailyProblemCount.value)
  dailyProblemCount.value = String(normalized)
  dailyMessage.value = `✅ 每日题数已保存为 ${normalized} 题`
  dailyMessageType.value = 'success'
}

function saveAiConfig() {
  if (!aiKey.value || !aiBase.value || !aiModel.value) {
    aiMessage.value = '请充填全部字段'
    aiMessageType.value = 'error'
    return
  }
  localStorage.setItem('ai_api_base', aiBase.value.trim())
  localStorage.setItem('ai_api_key', aiKey.value.trim())
  localStorage.setItem('ai_model', aiModel.value.trim())
  aiMessage.value = '✅ AI 配置已保存！现在可以到题目页使用 AI 辅导功能了'
  aiMessageType.value = 'success'
}

const statusClass = computed(() =>
  store.loginStatus.isLoggedIn ? 'status-ok' : 'status-none'
)

async function handleSave() {
  if (!session.value || !csrfToken.value) {
    message.value = '请输入 Session 和 CSRF Token'
    messageType.value = 'error'
    return
  }
  saving.value = true
  message.value = ''
  try {
    const result = await store.login(session.value.trim(), csrfToken.value.trim())
    if (result.isLoggedIn) {
      message.value = `🎉 验证成功！欢迎 ${result.username}`
      messageType.value = 'success'
    } else {
      message.value = '❌ Cookie 无效，请重新获取'
      messageType.value = 'error'
    }
  } catch (e) {
    message.value = '网络错误: ' + (e.response?.data?.detail || e.message)
    messageType.value = 'error'
  } finally {
    saving.value = false
  }
}

async function handleLogout() {
  await axios.post('/api/auth/logout')
  store.loginStatus = { isLoggedIn: false, username: '' }
  localStorage.removeItem('session')
  localStorage.removeItem('csrf_token')
  session.value = ''
  csrfToken.value = ''
  message.value = '已断开连接'
  messageType.value = 'success'
}
</script>
