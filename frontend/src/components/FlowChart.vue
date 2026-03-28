<template>
  <div class="flowchart-wrapper">
    <div class="section-label">📊 算法流程图</div>
    <div ref="container" class="mermaid-container">
      <div v-if="loading" class="chart-loading">渲染流程图中...</div>
      <div v-else-if="error" class="chart-error">{{ error }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import mermaid from 'mermaid'

const props = defineProps({ chart: String })
const container = ref(null)
const loading = ref(true)
const error = ref('')
let chartId = 0

mermaid.initialize({
  startOnLoad: false,
  theme: 'dark',
  themeVariables: {
    primaryColor: '#1e3a5f',
    primaryTextColor: '#e6edf3',
    primaryBorderColor: '#58a6ff',
    lineColor: '#58a6ff',
    secondaryColor: '#0d1117',
    tertiaryColor: '#161b22',
    background: '#0d1117',
    mainBkg: '#161b22',
    nodeBorder: '#30363d',
    clusterBkg: '#161b22',
    titleColor: '#e6edf3',
    edgeLabelBackground: '#0d1117',
    fontFamily: 'ui-monospace, monospace'
  }
})

async function renderChart() {
  if (!props.chart || !container.value) return
  loading.value = true
  error.value = ''
  try {
    chartId++
    const id = `mermaid-${Date.now()}-${chartId}`
    const { svg } = await mermaid.render(id, props.chart)
    if (container.value) {
      container.value.innerHTML = svg
    }
  } catch (e) {
    error.value = '流程图渲染失败：' + e.message
  } finally {
    loading.value = false
  }
}

onMounted(renderChart)
watch(() => props.chart, renderChart)
</script>
