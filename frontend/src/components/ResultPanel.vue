<template>
  <div class="result-panel">
    <!-- 提交按钮 -->
    <div class="submit-row">
      <button
        class="btn-submit"
        :class="{ loading: submitting }"
        :disabled="submitting || !store.loginStatus.isLoggedIn"
        @click="handleSubmit"
      >
        <span v-if="submitting">⏳ 提交中...</span>
        <span v-else>🚀 提交到 LeetCode</span>
      </button>
      <div v-if="!store.loginStatus.isLoggedIn" class="login-warning">
        ⚠️ 请先在<RouterLink to="/settings">设置</RouterLink>中配置 LeetCode Cookie
      </div>
    </div>

    <!-- 结果展示 -->
    <transition name="slide-up">
      <div v-if="result" class="result-box" :class="resultClass">
        <div class="result-header">
          <span class="result-icon">{{ resultIcon }}</span>
          <span class="result-status">{{ resultStatusCn }}</span>
          <button class="close-btn" @click="result = null">✕</button>
        </div>

        <div class="result-body">
          <!-- 通过 -->
          <template v-if="result.status_msg === 'Accepted'">
            <div class="result-grid">
              <div class="result-stat">
                <div class="stat-label">运行时间</div>
                <div class="stat-value green">{{ result.status_runtime }}</div>
                <div class="stat-pct" v-if="result.runtime_percentile">
                  击败 {{ result.runtime_percentile?.toFixed(1) }}% 用户
                </div>
              </div>
              <div class="result-stat">
                <div class="stat-label">内存消耗</div>
                <div class="stat-value blue">{{ result.status_memory }}</div>
                <div class="stat-pct" v-if="result.memory_percentile">
                  击败 {{ result.memory_percentile?.toFixed(1) }}% 用户
                </div>
              </div>
              <div class="result-stat">
                <div class="stat-label">通过测试用例</div>
                <div class="stat-value">{{ result.total_correct }} / {{ result.total_testcases }}</div>
              </div>
            </div>
          </template>

          <!-- 错误 -->
          <template v-else>
            <div class="result-error-section">
              <div v-if="result.last_testcase" class="error-case">
                <div class="error-label">❌ 未通过测试</div>
                <pre class="error-input">输入: {{ result.last_testcase }}</pre>
              </div>
              <div v-if="result.expected_output" class="error-case">
                <pre class="error-expected">期望输出: {{ result.expected_output }}</pre>
              </div>
              <div v-if="result.code_output" class="error-case">
                <pre class="error-got">你的输出: {{ result.code_output }}</pre>
              </div>
              <div v-if="result.full_compile_error || result.compile_error" class="error-case">
                <pre class="error-compile">编译错误: {{ result.full_compile_error || result.compile_error }}</pre>
              </div>
              <div v-if="result.full_runtime_error" class="error-case">
                <pre class="error-runtime">运行错误: {{ result.full_runtime_error }}</pre>
              </div>
            </div>
            <div class="pass-count" v-if="result.total_correct !== undefined">
              通过 {{ result.total_correct }} / {{ result.total_testcases }} 个测试用例
            </div>
          </template>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useProblemStore } from '../stores/problemStore.js'

const props = defineProps({
  problem: Object,
  code: String,
  lang: String
})

const store = useProblemStore()
const submitting = ref(false)
const result = ref(null)
const pollErrors = ref(0)

const statusMap = {
  'Accepted': { cn: '✅ 通过！', cls: 'accepted' },
  'Wrong Answer': { cn: '❌ 答案错误', cls: 'wrong' },
  'Time Limit Exceeded': { cn: '⏱ 超时', cls: 'tle' },
  'Memory Limit Exceeded': { cn: '💾 内存超限', cls: 'mle' },
  'Runtime Error': { cn: '💥 运行错误', cls: 'error' },
  'Compile Error': { cn: '🔧 编译错误', cls: 'compile-error' },
  'Output Limit Exceeded': { cn: '📤 输出超限', cls: 'wrong' }
}

const resultStatusCn = computed(() => {
  if (!result.value) return ''
  return statusMap[result.value.status_msg]?.cn || result.value.status_msg
})

const resultClass = computed(() => {
  if (!result.value) return ''
  return statusMap[result.value.status_msg]?.cls || 'wrong'
})

const resultIcon = computed(() => {
  if (!result.value) return ''
  if (result.value.status_msg === 'Accepted') return '🎉'
  return '😓'
})

async function handleSubmit() {
  if (!props.code || !props.problem) return
  submitting.value = true
  result.value = null
  pollErrors.value = 0

  try {
    // 1. 提交代码
    const submitRes = await store.submitCode(
      props.problem.slug,
      props.code,
      props.lang,
      props.problem.id
    )

    if (submitRes.submission_id) {
      // 2. 轮询结果
      const res = await store.pollResult(submitRes.submission_id)
      result.value = res
      if (res.status_msg === 'Accepted') {
        store.markCompleted(props.problem.id)
      }
    } else {
      result.value = { status_msg: 'Error', message: submitRes.error || '提交失败' }
    }
  } catch (e) {
    result.value = {
      status_msg: 'Error',
      message: e.response?.data?.detail || e.message || '网络错误'
    }
  } finally {
    submitting.value = false
  }
}
</script>
