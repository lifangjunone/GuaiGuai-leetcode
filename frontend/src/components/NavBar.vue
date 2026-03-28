<template>
  <nav class="navbar">
    <div class="nav-left">
      <RouterLink to="/" class="nav-logo">
        <span class="logo-icon">🔥</span>
        <span class="logo-text">每日刷题</span>
      </RouterLink>
    </div>
    <div class="nav-right">
      <div class="streak-badge" v-if="store.completedToday > 0">
        <span class="streak-icon">⚡</span>
        <span>今日 {{ store.completedToday }}/{{ store.dailyProblemCount }}</span>
      </div>
      <div class="login-status" :class="store.loginStatus.isLoggedIn ? 'logged-in' : 'logged-out'">
        <span v-if="store.loginStatus.isLoggedIn">
          ✅ {{ store.loginStatus.username }}
        </span>
        <span v-else>⚠️ 未连接LeetCode</span>
      </div>
      <RouterLink to="/settings" class="nav-btn">⚙️ 设置</RouterLink>
    </div>
  </nav>
</template>

<script setup>
import { useProblemStore } from '../stores/problemStore.js'
const store = useProblemStore()
</script>
