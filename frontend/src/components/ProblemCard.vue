<template>
  <RouterLink :to="`/problem/${problem.slug}`" class="problem-card" :class="`diff-${problem.difficulty.toLowerCase()}`">
    <div class="card-header">
      <div class="card-id">#{{ problem.id }}</div>
      <div class="card-diff" :class="`badge-${problem.difficulty.toLowerCase()}`">
        {{ problem.difficulty === 'Easy' ? '简单' : problem.difficulty === 'Medium' ? '中等' : '困难' }}
      </div>
      <div class="card-done" v-if="isDone">✅</div>
    </div>

    <h3 class="card-title">{{ problem.titleCn }}</h3>
    <p class="card-title-en">{{ problem.title }}</p>

    <p class="card-explain">{{ problem.simpleExplanation?.slice(0, 80) }}...</p>

    <div class="card-tags">
      <span v-for="tag in problem.tags?.slice(0,3)" :key="tag" class="tag">{{ tag }}</span>
    </div>

    <div class="card-footer">
      <div class="company-list">
        <span v-for="co in problem.companies?.slice(0,3)" :key="co" class="company">{{ co }}</span>
      </div>
      <div class="freq-bar">
        <div class="freq-fill" :style="{width: problem.frequency + '%'}"></div>
        <span class="freq-text">热度 {{ problem.frequency }}%</span>
      </div>
    </div>
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'
import { useProblemStore } from '../stores/problemStore.js'

const props = defineProps({ problem: Object })
const store = useProblemStore()
const isDone = computed(() => store.completedProblems.includes(props.problem.id))
</script>
