<template>
  <div class="step-explanation">
    <!-- 一句话说明 -->
    <div class="simple-explain">
      <div class="section-label">💬 通俗理解</div>
      <p class="explain-text" v-html="formatText(problem.simpleExplanation)"></p>
    </div>

    <!-- 核心思路 -->
    <div class="key-insight">
      <div class="insight-box">{{ problem.keyInsight }}</div>
    </div>

    <!-- 复杂度 -->
    <div class="complexity-row">
      <div class="complex-item">
        <span class="complex-label">⏱ 时间复杂度</span>
        <span class="complex-value">{{ problem.complexity?.time }}</span>
        <span class="complex-desc">{{ problem.complexity?.timeCn }}</span>
      </div>
      <div class="complex-item">
        <span class="complex-label">🗄 空间复杂度</span>
        <span class="complex-value">{{ problem.complexity?.space }}</span>
        <span class="complex-desc">{{ problem.complexity?.spaceCn }}</span>
      </div>
    </div>

    <!-- 步骤列表 -->
    <div class="steps-section">
      <div class="section-label">📋 解题步骤</div>
      <div class="steps-list">
        <div
          v-for="(step, i) in problem.steps"
          :key="i"
          class="step-item"
          :class="{ active: activeStep === i }"
          @click="activeStep = i"
        >
          <div class="step-header">
            <div class="step-number">{{ step.step }}</div>
            <div class="step-title">{{ step.title }}</div>
          </div>
          <div class="step-body" v-if="activeStep === i">
            <p class="step-desc">{{ step.desc }}</p>
            <pre v-if="step.visual" class="step-visual"><code>{{ step.visual }}</code></pre>
            <pre v-if="step.code" class="step-visual"><code>{{ step.code }}</code></pre>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

defineProps({ problem: Object })

const activeStep = ref(0)

function formatText(text) {
  if (!text) return ''
  return text.replace(/\n/g, '<br>')
}
</script>
