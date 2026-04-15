<template>
  <div class="app">
    <Transition name="screen" mode="out-in">
      <IntroScreen v-if="screen === 'intro'" @start="startTest" @gallery="screen = 'gallery'" />
      <TypeGallery v-else-if="screen === 'gallery'" @back="screen = 'intro'" @select="openDetail" />
      <TypeDetail v-else-if="screen === 'detail'" :code="detailCode" @back="screen = 'gallery'" />
      <TestScreen v-else-if="screen === 'test'" :key="testKey" @submit="onSubmit" @back="screen = 'intro'" />
      <div v-else-if="screen === 'loading'" class="loading" key="loading">
        <div class="loading__spinner"></div>
        <p class="loading__text">{{ loadingText }}</p>
      </div>
      <ResultScreen v-else-if="screen === 'result'" :result="result" @restart="startTest" @home="screen = 'intro'" />
    </Transition>
    <Transition name="screen">
      <div v-if="toast" class="toast">{{ toast }}</div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, provide } from 'vue'
import IntroScreen from './components/IntroScreen.vue'
import TestScreen from './components/TestScreen.vue'
import ResultScreen from './components/ResultScreen.vue'
import TypeGallery from './components/TypeGallery.vue'
import TypeDetail from './components/TypeDetail.vue'

const screen = ref('intro')
const result = ref(null)
const toast = ref('')
const testKey = ref(0)
const loadingText = ref('')
const detailCode = ref('')

const loadingSteps = [
  '正在扫描你的班味浓度...',
  '正在评估你的摸鱼段位...',
  '正在分析你的向上管理能力...',
  '正在计算你的跑路指数...',
  '正在匹配你的职场灵魂...',
  '鉴定完毕！'
]

function startTest() {
  result.value = null
  testKey.value++
  screen.value = 'test'
  window.scrollTo({ top: 0 })
}

function openDetail(code) {
  detailCode.value = code
  screen.value = 'detail'
  window.scrollTo({ top: 0 })
}

async function onSubmit(computedResult) {
  screen.value = 'loading'

  for (let i = 0; i < loadingSteps.length; i++) {
    loadingText.value = loadingSteps[i]
    await sleep(600 + Math.random() * 400)
  }

  result.value = computedResult
  screen.value = 'result'
  window.scrollTo({ top: 0 })
}

function showToast(msg) {
  toast.value = msg
  setTimeout(() => { toast.value = '' }, 2000)
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms))
}

provide('showToast', showToast)
</script>
