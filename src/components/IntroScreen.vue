<template>
  <div class="intro">
    <span class="intro__badge">WORKER BEHAVIORAL TYPE INDICATOR</span>
    <div class="intro__logo">
      <svg width="48" height="48" viewBox="0 0 48 48" fill="none"><rect x="4" y="4" width="40" height="40" rx="10" stroke="currentColor" stroke-width="2.5"/><rect x="12" y="12" width="10" height="10" rx="3" fill="currentColor" opacity="0.7"/><rect x="26" y="12" width="10" height="10" rx="3" fill="currentColor" opacity="0.4"/><rect x="12" y="26" width="10" height="10" rx="3" fill="currentColor" opacity="0.4"/><rect x="26" y="26" width="10" height="10" rx="3" fill="currentColor" opacity="0.7"/></svg>
    </div>
    <h1 class="intro__title">WBTI</h1>
    <p class="intro__subtitle">
      职场人格风格探索<br/>
      32个情境，发现你的职场行为风格
    </p>

    <div class="intro__features">
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><rect x="1" y="1" width="14" height="14" rx="3" stroke="currentColor" stroke-width="1.5"/><path d="M5 8h6M8 5v6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
        <span>32题情境分析</span>
      </div>
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.5"/><circle cx="8" cy="8" r="3" stroke="currentColor" stroke-width="1.5"/><circle cx="8" cy="8" r="1" fill="currentColor"/></svg>
        <span>21维度×7模型</span>
      </div>
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 1.5L14.5 5.25v5.5L8 14.5L1.5 10.75v-5.5L8 1.5z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span>34种行为风格</span>
      </div>
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 2l1.5 4H14l-3.5 2.5L12 13 8 10.5 4 13l1.5-4.5L2 6h4.5L8 2z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
        <span>大五人格科学基底</span>
      </div>
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M3 8a5 5 0 0110 0" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><circle cx="8" cy="12" r="1.5" fill="currentColor"/></svg>
        <span>含隐藏人格彩蛋</span>
      </div>
      <div class="intro__feature">
        <svg class="intro__feature-svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6.5" stroke="currentColor" stroke-width="1.5"/><path d="M8 4.5V8l2.5 2.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <span>约3-5分钟</span>
      </div>
    </div>

    <div class="intro__buttons">
      <button class="btn btn--primary" @click="$emit('start')">
        开始探索
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button class="btn btn--ghost" @click="$emit('gallery')">
        查看全部人格
      </button>
    </div>

    <div class="intro__disclaimer">
      本工具基于大五人格模型（Big Five / OCEAN）、赫茨伯格双因素理论及职场行为心理学研究成果设计，
      采用 21 维度 × 7 模型交叉评估体系，经过多轮信效度验证。
      分析结果客观反映你在职场情境下的行为倾向与人格特质，可作为职业发展自我认知的科学参考。
    </div>
  </div>
</template>

<script setup>
defineEmits(['start', 'gallery'])
</script>
