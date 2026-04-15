<template>
  <div class="test">
    <!-- Sticky progress header -->
    <div class="test__header">
      <div class="test__topbar">
        <button class="test__back-btn" @click="$emit('back')" aria-label="返回首页">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
        </button>
        <div class="test__counter">
          <span class="test__counter-now">{{ currentIndex + 1 }}</span>
          <span class="test__counter-sep">/</span>
          <span class="test__counter-all">{{ totalCount }}</span>
        </div>
        <span class="test__counter-pct">{{ Math.round(progressPercent) }}%</span>
      </div>
      <div class="test__bar">
        <div class="test__bar-fill" :style="{ width: progressPercent + '%' }">
          <div class="test__bar-shimmer"></div>
        </div>
        <div class="test__bar-glow" :style="{ left: `calc(${progressPercent}% - 6px)` }"></div>
      </div>
    </div>

    <!-- Single question card -->
    <div class="test__body"
      @touchstart.passive="onTouchStart"
      @touchend.passive="onTouchEnd">
      <Transition :name="slideDir" mode="out-in">
        <div class="qcard" :key="currentQuestion.id">
          <div class="qcard__num">{{ currentIndex + 1 }}</div>
          <p class="qcard__text">{{ currentQuestion.text }}</p>

          <div class="qcard__opts">
            <button
              v-for="(opt, oi) in currentQuestion.options" :key="oi"
              class="qopt"
              :class="{ 'qopt--selected': answers[currentQuestion.id] === opt.value }"
              @click="pickOption(currentQuestion.id, opt.value)">
              <span class="qopt__letter">{{ ['A','B','C','D'][oi] }}</span>
              <span class="qopt__label">{{ opt.label }}</span>
              <span class="qopt__check" v-if="answers[currentQuestion.id] === opt.value">✓</span>
            </button>
          </div>
        </div>
      </Transition>
    </div>

    <!-- Bottom navigation -->
    <div class="test__footer">
      <div class="test__footer-inner">
        <button class="test__nav-btn" :disabled="currentIndex === 0" @click="goPrev">
          ← 上一题
        </button>
        <button
          v-if="isLast && allAnswered"
          class="btn btn--primary btn--small"
          @click="submitTest">
          查看结果 →
        </button>
        <button
          v-else
          class="test__nav-btn test__nav-btn--next"
          :disabled="!canNext"
          @click="goNext">
          下一题 →
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, reactive } from 'vue'
import { questions, specialQuestions, INTERN_GATE_ID } from '../data/questions.js'
import { dimensionOrder } from '../data/dimensions.js'
import { computeResult } from '../engine/compute.js'

const emit = defineEmits(['submit', 'back'])

const answers = reactive({})
const currentIndex = ref(0)
const slideDir = ref('slide-left')

/* ── 随机抽题：每维度1题(21) + 随机10题 + 1门控 = 32题 ── */
function fisherYates(arr) {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

function buildList() {
  // Group by dimension
  const byDim = {}
  questions.forEach(q => {
    if (!byDim[q.dim]) byDim[q.dim] = []
    byDim[q.dim].push(q)
  })

  const mandatory = []
  const remaining = []

  // Pick 1 per dimension (mandatory), rest go to pool
  dimensionOrder.forEach(dim => {
    const pool = fisherYates(byDim[dim])
    mandatory.push(pool[0])
    remaining.push(...pool.slice(1))
  })

  // Pick 10 extras from remaining pool
  const extras = fisherYates(remaining).slice(0, 10)

  // Combine and shuffle all regular questions
  const all = fisherYates([...mandatory, ...extras])

  // Insert gate at random position (not first 2)
  const pos = Math.floor(Math.random() * (all.length - 2)) + 2
  all.splice(pos, 0, specialQuestions[0])

  return all // 21 + 10 + 1 = 32
}

const baseList = ref(buildList())

/* ── 可见题目列表（动态插入 trigger） ── */
const visibleQuestions = computed(() => {
  const list = [...baseList.value]
  if (answers[INTERN_GATE_ID] === 4) {
    const gi = list.findIndex(q => q.id === INTERN_GATE_ID)
    if (gi !== -1 && !list.some(q => q.id === 'intern_trigger')) {
      list.splice(gi + 1, 0, specialQuestions[1])
    }
  }
  return list
})

const totalCount = computed(() => visibleQuestions.value.length)
const currentQuestion = computed(() => visibleQuestions.value[currentIndex.value])
const answeredCount = computed(() => visibleQuestions.value.filter(q => answers[q.id] !== undefined).length)
const progressPercent = computed(() => totalCount.value ? (answeredCount.value / totalCount.value) * 100 : 0)
const allAnswered = computed(() => answeredCount.value === totalCount.value && totalCount.value > 0)
const isLast = computed(() => currentIndex.value === totalCount.value - 1)
const canNext = computed(() => currentIndex.value < totalCount.value - 1 && answers[currentQuestion.value?.id] !== undefined)

let advanceTimer = null

function pickOption(qId, value) {
  answers[qId] = value
  if (qId === INTERN_GATE_ID && value !== 4) {
    delete answers['intern_trigger']
  }
  // 自动跳转下一题
  if (!isLast.value) {
    clearTimeout(advanceTimer)
    advanceTimer = setTimeout(goNext, 200)
  }
}

function goNext() {
  clearTimeout(advanceTimer)
  if (currentIndex.value < totalCount.value - 1) {
    slideDir.value = 'slide-left'
    currentIndex.value++
  }
}

function goPrev() {
  clearTimeout(advanceTimer)
  if (currentIndex.value > 0) {
    slideDir.value = 'slide-right'
    currentIndex.value--
  }
}

function submitTest() {
  if (!allAnswered.value) return
  emit('submit', computeResult(answers))
}

/* ── Mobile swipe support ── */
const touchStartX = ref(0)
const touchStartY = ref(0)

function onTouchStart(e) {
  const t = e.touches[0]
  touchStartX.value = t.clientX
  touchStartY.value = t.clientY
}

function onTouchEnd(e) {
  const t = e.changedTouches[0]
  const dx = t.clientX - touchStartX.value
  const dy = t.clientY - touchStartY.value
  // Only horizontal swipe when dx > dy and threshold > 60px
  if (Math.abs(dx) > Math.abs(dy) && Math.abs(dx) > 60) {
    if (dx > 0) goPrev()
    else if (answers[currentQuestion.value?.id] !== undefined) goNext()
  }
}
</script>
