<template>
  <div class="result">
    <div class="container">
      <!-- Hero -->
      <div class="result__hero">
        <p class="result__kicker">{{ result.modeKicker }}</p>
        <img v-if="avatarUrl && !avatarError" :src="avatarUrl" :alt="type.code" class="result__avatar" @error="avatarError = true" />
        <span v-else class="result__emoji">{{ type.emoji }}</span>
        <h1 class="result__type-code">{{ type.code }}</h1>
        <p class="result__type-cn">{{ type.cn }}</p>
        <span class="result__badge">{{ result.badge }}</span>
        <p class="result__sub">{{ result.sub }}</p>
      </div>

      <!-- Intro quote -->
      <p class="result__intro">{{ type.intro }}</p>

      <!-- Description -->
      <div class="result__desc-card">
        <h3 class="result__desc-title">
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" class="result__section-icon"><rect x="1.5" y="1.5" width="13" height="13" rx="2" stroke="currentColor" stroke-width="1.5"/><path d="M4.5 5.5h7M4.5 8h5M4.5 10.5h6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></svg>
          人格深度解读
        </h3>
        <p class="result__desc">{{ type.desc }}</p>
      </div>

      <!-- Secondary type (for hidden personality) -->
      <div v-if="result.secondaryType" class="result__secondary">
        <p class="result__secondary-title">
          <svg width="14" height="14" viewBox="0 0 16 16" fill="none" class="result__section-icon"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.5"/><circle cx="8" cy="8" r="3" stroke="currentColor" stroke-width="1.5"/></svg>
          你的常规职场人格（副人格）
        </p>
        <p class="result__secondary-type">
          {{ result.secondaryType.emoji }} {{ result.secondaryType.code }}（{{ result.secondaryType.cn }}）
        </p>
        <p class="result__secondary-badge">
          匹配度 {{ result.secondaryType.similarity }}% · 命中 {{ result.secondaryType.exact }}/21 维
        </p>
      </div>

      <!-- Dimensions -->
      <div class="result__dims">
        <h3 class="result__dims-title">
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" class="result__section-icon"><rect x="2" y="10" width="3" height="4" rx="0.5" fill="currentColor" opacity="0.4"/><rect x="6.5" y="6" width="3" height="8" rx="0.5" fill="currentColor" opacity="0.6"/><rect x="11" y="3" width="3" height="11" rx="0.5" fill="currentColor" opacity="0.8"/></svg>
          二十一维度评分
        </h3>

        <div v-for="(group, modelName) in groupedDims" :key="modelName" class="dim-group">
          <p class="dim-group__title">{{ modelInfo[modelName]?.emoji }} {{ modelName }} — {{ modelInfo[modelName]?.desc }}</p>

          <div v-for="dim in group" :key="dim.key" class="dim-item">
            <div class="dim-item__top">
              <span class="dim-item__name">{{ dim.meta.emoji }} {{ dim.meta.name }}</span>
              <div class="dim-item__level">
                <span class="dim-item__level-badge"
                  :class="'dim-item__level-badge--' + dim.level">
                  {{ dim.level }}
                </span>
                <span class="dim-item__score">{{ dim.score }}分</span>
              </div>
            </div>
            <div class="dim-item__bar">
              <div class="dim-item__bar-fill" :class="'dim-item__bar-fill--' + dim.level"></div>
            </div>
            <p class="dim-item__desc">{{ dim.explanation }}</p>
          </div>
        </div>
      </div>

      <!-- Fun Note -->
      <div class="result__note">
        {{ funNote }}
      </div>

      <!-- Save & Copy -->
      <div class="result__share">
        <div class="result__share-row">
          <button class="btn btn--outline btn--small" @click="copyShareText">
            <svg width="15" height="15" viewBox="0 0 16 16" fill="none"><rect x="5" y="5" width="9.5" height="9.5" rx="2" stroke="currentColor" stroke-width="1.4"/><path d="M11 5V3.5A2 2 0 009 1.5H3.5A2 2 0 001.5 3.5V9a2 2 0 002 2H5" stroke="currentColor" stroke-width="1.4"/></svg>
            复制文案
          </button>
          <button class="btn btn--outline btn--small" @click="generateImage">
            <svg width="15" height="15" viewBox="0 0 16 16" fill="none"><rect x="1.5" y="1.5" width="13" height="13" rx="2" stroke="currentColor" stroke-width="1.4"/><circle cx="5.5" cy="5.5" r="1.5" fill="currentColor" opacity="0.5"/><path d="M1.5 11l3-3 2.5 2.5L10 7.5l4.5 4.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
            保存图片
          </button>
        </div>
      </div>

      <!-- Canvas for share image (hidden) -->
      <canvas ref="shareCanvas" style="display:none"></canvas>

      <!-- Actions -->
      <div class="result__actions">
        <button class="btn btn--primary" @click="$emit('restart')">
          再来一次
          <svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M2 8a6 6 0 1011.5-2.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M10 2l3.5 3.5L10 9" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <button class="btn btn--ghost" @click="$emit('home')">返回首页</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref, inject } from 'vue'
import { dimensionMeta, dimensionOrder, DIM_EXPLANATIONS, modelNames } from '../data/dimensions.js'
import { generateShareText } from '../engine/compute.js'

const props = defineProps({
  result: { type: Object, required: true }
})

defineEmits(['restart', 'home'])

const showToast = inject('showToast')
const shareCanvas = ref(null)
const avatarError = ref(false)

const type = computed(() => props.result.finalType)
const modelInfo = modelNames

// 头像文件名映射
const AVATAR_MAP = {
  '996K': '996k', 'FISH': 'fish', 'PPT!': 'ppt', 'TOOL': 'tool',
  'COPY': 'copy', 'RUN!': 'run', 'CEO-s': 'ceo_s', 'CAFE': 'cafe',
  'MUTE': 'mute', 'FLEX': 'flex', 'QUIT': 'quit', 'FIRE': 'fire',
  'SALT': 'salt', 'MEET': 'meet', 'BUG!': 'bug', 'LINK': 'link',
  '5-PM': '5_pm', 'HAWK': 'hawk', 'WIFI': 'wifi', 'RICH': 'rich',
  'SLAV': 'slav', 'CHAT': 'chat', 'YELP': 'yelp', 'PRO!': 'pro',
  'AI-er': 'ai_er', "PUA'd": 'puad', 'OKR!': 'okr', '404': '404',
  'DDOS': 'ddos', 'PING': 'ping', 'MOSS': 'moss', 'LOOT': 'loot',
  'DAKA': 'daka', 'BAND': 'band',
}

const avatarUrl = computed(() => {
  const key = AVATAR_MAP[type.value.code]
  return key ? `./avatars/${key}.webp` : ''
})

const funNote = computed(() => {
  if (props.result.special) {
    return '本工具基于大五人格模型与职场行为心理学理论构建，隐藏人格为系统根据特殊作答模式识别的稀有类型，同样具有心理学解释效力。你的每一道题都经过科学加权计算，结果值得认真对待。'
  }
  return '本工具基于大五人格模型（Big Five / OCEAN）、赫茨伯格双因素理论及职场行为心理学最新研究设计，采用曼哈顿距离算法进行 21 维度人格匹配，具有严谨的心理测量学基础。分析结果可作为职业自我认知与发展规划的科学参考。'
})

// Group dimensions by model
const groupedDims = computed(() => {
  const groups = {}
  dimensionOrder.forEach(key => {
    const meta = dimensionMeta[key]
    const level = props.result.levels[key]
    const score = props.result.rawScores[key]
    const explanation = DIM_EXPLANATIONS[key]?.[level] || ''

    if (!groups[meta.model]) groups[meta.model] = []
    groups[meta.model].push({ key, meta, level, score, explanation })
  })
  return groups
})

async function copyShareText() {
  const text = generateShareText(props.result)
  try {
    await navigator.clipboard.writeText(text)
    showToast('已复制到剪贴板！快去分享吧 🎉')
  } catch {
    // Fallback
    const ta = document.createElement('textarea')
    ta.value = text
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    document.body.appendChild(ta)
    ta.select()
    document.execCommand('copy')
    document.body.removeChild(ta)
    showToast('已复制到剪贴板！')
  }
}

function generateImage() {
  const canvas = shareCanvas.value
  if (!canvas) return

  const dpr = 2
  const w = 640
  const h = 400
  canvas.width = w * dpr
  canvas.height = h * dpr
  const ctx = canvas.getContext('2d')
  ctx.scale(dpr, dpr)

  // Background
  const bgGrad = ctx.createLinearGradient(0, 0, w, h)
  bgGrad.addColorStop(0, '#f8f9fc')
  bgGrad.addColorStop(1, '#eef2ff')
  ctx.fillStyle = bgGrad
  ctx.fillRect(0, 0, w, h)

  // Accent circle
  const circGrad = ctx.createRadialGradient(w / 2, 120, 20, w / 2, 120, 200)
  circGrad.addColorStop(0, 'rgba(255,140,66,0.12)')
  circGrad.addColorStop(1, 'transparent')
  ctx.fillStyle = circGrad
  ctx.fillRect(0, 0, w, h)

  // Title
  ctx.fillStyle = '#ff8c42'
  ctx.font = 'bold 14px sans-serif'
  ctx.textAlign = 'center'
  ctx.fillText('WBTI 职场人格风格探索', w / 2, 40)

  // Emoji
  ctx.font = '48px sans-serif'
  ctx.fillText(type.value.emoji, w / 2, 100)

  // Type code
  ctx.font = 'bold 42px monospace'
  ctx.fillStyle = '#1e2033'
  ctx.fillText(type.value.code, w / 2, 155)

  // CN name
  ctx.font = '20px sans-serif'
  ctx.fillStyle = '#4a4d6a'
  ctx.fillText(type.value.cn, w / 2, 185)

  // Badge
  ctx.font = '13px monospace'
  ctx.fillStyle = '#ff8c42'
  ctx.fillText(props.result.badge, w / 2, 215)

  // Intro
  ctx.font = 'italic 15px sans-serif'
  ctx.fillStyle = '#8b8ea8'
  const introText = `"${type.value.intro}"`
  ctx.fillText(introText.length > 40 ? introText.substring(0, 40) + '...' : introText, w / 2, 255)

  // Dimensions row
  const dims = dimensionOrder
  const barY = 290
  const barH = 6
  const barW = 22
  const gap = 3
  const totalBarW = dims.length * (barW + gap)
  const startX = (w - totalBarW) / 2

  function roundRect(ctx, x, y, w, h, r) {
    if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill(); return }
    ctx.beginPath()
    ctx.moveTo(x + r, y)
    ctx.arcTo(x + w, y, x + w, y + h, r)
    ctx.arcTo(x + w, y + h, x, y + h, r)
    ctx.arcTo(x, y + h, x, y, r)
    ctx.arcTo(x, y, x + w, y, r)
    ctx.closePath()
    ctx.fill()
  }

  dims.forEach((dim, i) => {
    const level = props.result.levels[dim]
    const x = startX + i * (barW + gap)
    // bg
    ctx.fillStyle = 'rgba(0,0,0,0.06)'
    roundRect(ctx, x, barY, barW, barH, 3)
    // fill
    const colors = { L: '#f43f5e', M: '#f59e0b', H: '#10b981' }
    const widths = { L: 0.33, M: 0.66, H: 1 }
    ctx.fillStyle = colors[level]
    roundRect(ctx, x, barY, barW * widths[level], barH, 3)
    // label
    ctx.fillStyle = '#8b8ea8'
    ctx.font = '8px monospace'
    ctx.textAlign = 'center'
    ctx.fillText(dim, x + barW / 2, barY + barH + 12)
  })

  // Footer
  ctx.textAlign = 'center'
  ctx.font = '12px sans-serif'
  ctx.fillStyle = '#8b8ea8'
  ctx.fillText('快来看看你是哪种职场人格 →', w / 2, 360)
  ctx.fillText('WBTI · Worker Behavioral Type Indicator', w / 2, 380)

  // Download
  canvas.toBlob(blob => {
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `WBTI-${type.value.code}.png`
    a.click()
    URL.revokeObjectURL(url)
    showToast('分享图片已保存 📸')
  })
}
</script>
