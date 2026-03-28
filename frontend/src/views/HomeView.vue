<template>
  <div class="home-view">
    <!-- 头部横幅 -->
    <div class="hero-banner">
      <div class="hero-content">
        <div class="hero-date">📅 {{ todayStr }}</div>
        <h1 class="hero-title">今日 {{ dailyTargetCount }} 道精选题</h1>
        <p class="hero-subtitle">🏆 大厂高频考题 · 通俗易懂 · 一步一步学</p>
        <div class="hero-progress">
          <div class="progress-bar">
            <div class="progress-fill" :style="{ width: progressWidth }"></div>
          </div>
          <span class="progress-text">今日完成 {{ store.completedToday }} / {{ dailyTargetCount }}</span>
        </div>
      </div>
    </div>

    <!-- 加载状态 -->
    <div v-if="store.loading" class="loading-container">
      <div class="spinner"></div>
      <p>正在加载今日题目...</p>
    </div>

    <!-- 错误状态 -->
    <div v-else-if="store.error" class="error-container">
      <div class="error-icon">😵</div>
      <p>{{ store.error }}</p>
      <button @click="store.fetchDailyProblems()" class="retry-btn">重新加载</button>
    </div>

    <!-- 题目列表 -->
    <div v-else class="problems-container">
      <div class="problems-grid">
        <ProblemCard
          v-for="(problem, i) in store.dailyProblems"
          :key="problem.id"
          :problem="problem"
          :style="{ animationDelay: i * 0.1 + 's' }"
          class="card-appear"
        />
      </div>

      <!-- 全部题库入口 -->
      <div class="explore-section">
        <h2>📚 全部题库</h2>
        <p>共 {{ allProblems.length }} 道精选高频题，随时练习</p>
        <div class="all-problems-grid">
          <RouterLink
            v-for="p in allProblems"
            :key="p.id"
            :to="`/problem/${p.slug}`"
            class="mini-problem-card"
            :class="`diff-${p.difficulty.toLowerCase()}`"
          >
            <span class="mini-id">#{{ p.id }}</span>
            <span class="mini-title">{{ p.titleCn }}</span>
            <span class="mini-diff">{{ diffCn(p.difficulty) }}</span>
          </RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'
import ProblemCard from '../components/ProblemCard.vue'
import { useProblemStore } from '../stores/problemStore.js'

const store = useProblemStore()
const allProblems = ref([])
const dailyTargetCount = computed(() => store.dailyProblemCount)
const progressWidth = computed(() => {
  if (dailyTargetCount.value <= 0) {
    return '0%'
  }

  return `${Math.min(100, (store.completedToday / dailyTargetCount.value) * 100)}%`
})

const today = new Date()
const todayStr = today.toLocaleDateString('zh-CN', {
  year: 'numeric', month: 'long', day: 'numeric', weekday: 'long'
})

function diffCn(d) {
  return d === 'Easy' ? '简单' : d === 'Medium' ? '中等' : '困难'
}

onMounted(async () => {
  await store.fetchDailyProblems()
  try {
    const { data } = await axios.get('/api/problems/all')
    allProblems.value = data.problems
  } catch {}
})
</script>
