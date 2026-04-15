<template>
  <div class="detail">
    <div class="detail__header">
      <div class="detail__topbar">
        <button class="detail__back-btn" @click="$emit('back')" aria-label="返回">
          ←
        </button>
        <span class="detail__nav-title">人格详情</span>
      </div>
    </div>

    <div class="detail__hero">
      <img
        v-if="avatarUrl && !avatarError"
        :src="avatarUrl"
        :alt="type.code"
        class="detail__avatar"
        @error="avatarError = true"
      />
      <span v-else class="detail__emoji">{{ type.emoji }}</span>
      <h1 class="detail__code">{{ type.code }}</h1>
      <p class="detail__cn">{{ type.cn }}</p>
      <p class="detail__intro">{{ type.intro }}</p>
    </div>

    <div class="detail__content">
      <div class="detail__desc-card">
        <h3 class="detail__desc-title">
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" class="result__section-icon"><rect x="1.5" y="1.5" width="13" height="13" rx="2" stroke="currentColor" stroke-width="1.5"/><path d="M4.5 5.5h7M4.5 8h5M4.5 10.5h6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></svg>
          人格深度解读
        </h3>
        <p class="detail__desc">{{ type.desc }}</p>
      </div>

      <div class="detail__actions">
        <button class="btn btn--primary btn--small" @click="$emit('back')">
          ← 返回全部人格
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { TYPE_LIBRARY } from '../data/types.js'

const props = defineProps({
  code: { type: String, required: true }
})

defineEmits(['back'])

const avatarError = ref(false)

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

const type = computed(() => TYPE_LIBRARY[props.code] || TYPE_LIBRARY['HAHA'])

const avatarUrl = computed(() => {
  const key = AVATAR_MAP[type.value.code]
  return key ? `./avatars/${key}.webp` : ''
})
</script>
