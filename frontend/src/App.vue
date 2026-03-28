<template>
  <div id="app-root">
    <NavBar />
    <main class="main-content">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import NavBar from './components/NavBar.vue'
import { useProblemStore } from './stores/problemStore.js'

const store = useProblemStore()
onMounted(() => store.verifyLogin())
</script>
