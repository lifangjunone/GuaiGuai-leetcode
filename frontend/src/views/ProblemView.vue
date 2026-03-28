<template>
  <div class="problem-view" v-if="store.currentProblem">
    <!-- 左侧：题目说明 + 图解 -->
    <div class="problem-left">
      <!-- 题头 -->
      <div class="problem-header">
        <RouterLink to="/" class="back-btn">← 返回</RouterLink>
        <div class="problem-meta">
          <span class="meta-id">#{{ problem.id }}</span>
          <span class="meta-title">{{ problem.titleCn }}</span>
          <span class="meta-en">{{ problem.title }}</span>
          <span class="meta-diff" :class="`badge-${problem.difficulty.toLowerCase()}`">
            {{ diffCn(problem.difficulty) }}
          </span>
        </div>
        <div class="company-badges">
          <span v-for="co in problem.companies" :key="co" class="company-badge">{{ co }}</span>
        </div>
      </div>

      <!-- Tab 切换 -->
      <div class="tab-bar">
        <button
          v-for="tab in tabs"
          :key="tab.key"
          class="tab-btn"
          :class="{ active: activeTab === tab.key }"
          @click="activeTab = tab.key"
        >
          {{ tab.label }}
        </button>
      </div>

      <div class="tab-content">
        <!-- 题目描述 -->
        <div v-if="activeTab === 'problem'" class="tab-problem">
          <div v-if="leetcodeContent" class="lc-content" v-html="leetcodeContent"></div>
          <div v-else class="fallback-content">
            <p>{{ problem.simpleExplanation }}</p>
            <div class="lc-link">
              <a :href="`https://leetcode.com/problems/${problem.slug}/`" target="_blank">
                🔗 在 LeetCode 查看完整题目
              </a>
            </div>
          </div>
        </div>

        <!-- 图解 + 步骤 -->
        <div v-if="activeTab === 'explain'" class="tab-explain">
          <StepExplanation :problem="problem" />
          <FlowChart v-if="problem.flowchart" :chart="problem.flowchart" />
        </div>

        <!-- 题解代码 -->
        <div v-if="activeTab === 'solution'" class="tab-solution">
          <div class="solution-lang-bar">
            <button
              v-for="lang in ['python', 'java', 'javascript']"
              :key="lang"
              class="sol-lang-btn"
              :class="{ active: solutionLang === lang }"
              @click="solutionLang = lang"
            >
              {{ lang }}
            </button>
          </div>
          <pre class="solution-code-block"><code>{{ problem.solution?.[solutionLang] || '暂无该语言题解' }}</code></pre>
        </div>

        <!-- AI 辅导 -->
        <div v-if="activeTab === 'ai'" class="tab-ai">
          <ChatPanel :problem="problem" :user-code="userCode" />
        </div>
      </div>
    </div>

    <!-- 右侧：代码编辑器 + 提交结果 -->
    <div class="problem-right">
      <CodeEditor
        :problem="problem"
        :code-snippets="codeSnippets"
        v-model:code="userCode"
        v-model:lang="userLang"
      />
      <ResultPanel
        :problem="problem"
        :code="userCode"
        :lang="userLang"
      />
    </div>
  </div>

  <div v-else-if="store.loading" class="loading-container">
    <div class="spinner"></div>
    <p>加载题目中...</p>
  </div>

  <div v-else class="error-container">
    <p>{{ store.error || '题目不存在' }}</p>
    <RouterLink to="/" class="retry-btn">← 返回首页</RouterLink>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import StepExplanation from '../components/StepExplanation.vue'
import FlowChart from '../components/FlowChart.vue'
import CodeEditor from '../components/CodeEditor.vue'
import ResultPanel from '../components/ResultPanel.vue'
import ChatPanel from '../components/ChatPanel.vue'
import { useProblemStore } from '../stores/problemStore.js'

const route = useRoute()
const store = useProblemStore()
const activeTab = ref('explain')
const solutionLang = ref('python')
const userCode = ref('')
const userLang = ref('python3')

const tabs = [
  { key: 'problem', label: '📋 题目' },
  { key: 'explain', label: '🧠 图解' },
  { key: 'solution', label: '💡 题解' },
  { key: 'ai', label: '🤖 AI辅导' },
]

const problem = computed(() => store.currentProblem)
const leetcodeContent = computed(() => store.leetcodeDetail?.content || '')
const codeSnippets = computed(() => store.leetcodeDetail?.codeSnippets || [])

function diffCn(d) {
  return d === 'Easy' ? '简单' : d === 'Medium' ? '中等' : '困难'
}

async function loadProblem(slug) {
  await store.fetchProblem(slug)
  // Try to fetch rich content from LeetCode (may fail if not logged in)
  store.fetchLeetcodeDetail(slug)
}

onMounted(() => loadProblem(route.params.slug))
watch(() => route.params.slug, (slug) => { if (slug) loadProblem(slug) })
</script>
