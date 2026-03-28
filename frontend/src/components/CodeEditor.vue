<template>
  <div class="code-editor-wrapper">
    <div class="editor-toolbar">
      <select v-model="selectedLang" class="lang-select">
        <option value="python3">Python</option>
        <option value="java">Java</option>
        <option value="javascript">JavaScript</option>
        <option value="cpp">C++</option>
      </select>
      <button class="btn-reset" @click="resetCode">↺ 重置</button>
      <button class="btn-solution" @click="showSolution = !showSolution">
        {{ showSolution ? '🙈 隐藏题解' : '💡 查看题解' }}
      </button>
    </div>

    <div ref="editorEl" class="monaco-container"></div>

    <!-- 题解 -->
    <div v-if="showSolution && solutionCode" class="solution-panel">
      <div class="solution-header">💡 参考题解（{{ selectedLang }}）</div>
      <pre class="solution-code"><code>{{ solutionCode }}</code></pre>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted, onBeforeUnmount, computed } from 'vue'
import loader from '@monaco-editor/loader'

const props = defineProps({
  problem: Object,
  codeSnippets: Array  // from LeetCode API
})

const emit = defineEmits(['update:code', 'update:lang'])

const selectedLang = ref('python3')
const editorEl = ref(null)
const showSolution = ref(false)
let editor = null

// LeetCode lang slug mapping
const langMap = {
  python3: 'python',
  java: 'java',
  javascript: 'javascript',
  cpp: 'cpp'
}

const solutionCode = computed(() => {
  const key = selectedLang.value === 'python3' ? 'python' : selectedLang.value
  return props.problem?.solution?.[key] || ''
})

function getDefaultCode() {
  // Try to use LeetCode's code snippet first
  if (props.codeSnippets?.length) {
    const snippet = props.codeSnippets.find(s => s.langSlug === selectedLang.value)
    if (snippet) return snippet.code
  }
  // Fallback to our solution (stripped of solution)
  const key = selectedLang.value === 'python3' ? 'python' : selectedLang.value
  const sol = props.problem?.solution?.[key] || ''
  if (sol) {
    // Return just the function signature
    const lines = sol.split('\n')
    return lines.slice(0, 2).join('\n') + '\n        # 在这里写你的代码\n        pass'
  }
  return '# 在这里写你的代码\n'
}

function resetCode() {
  if (editor) {
    editor.setValue(getDefaultCode())
  }
}

async function initEditor() {
  const monaco = await loader.init()
  const monacoLang = langMap[selectedLang.value] || 'python'

  editor = monaco.editor.create(editorEl.value, {
    value: getDefaultCode(),
    language: monacoLang,
    theme: 'vs-dark',
    fontSize: 14,
    fontFamily: "'JetBrains Mono', 'Fira Code', Consolas, monospace",
    minimap: { enabled: false },
    scrollBeyondLastLine: false,
    automaticLayout: true,
    tabSize: 4,
    lineNumbers: 'on',
    roundedSelection: false,
    wordWrap: 'on',
    padding: { top: 12 }
  })

  editor.onDidChangeModelContent(() => {
    emit('update:code', editor.getValue())
  })

  emit('update:code', editor.getValue())
  emit('update:lang', selectedLang.value)
}

watch(selectedLang, async (lang) => {
  if (!editor) return
  const monaco = await loader.init()
  const monacoLang = langMap[lang] || 'python'
  monaco.editor.setModelLanguage(editor.getModel(), monacoLang)
  editor.setValue(getDefaultCode())
  emit('update:lang', lang)
})

watch(() => props.problem, () => {
  if (editor) editor.setValue(getDefaultCode())
})

onMounted(initEditor)
onBeforeUnmount(() => { if (editor) editor.dispose() })
</script>
