<template>
  <div class="gallery">
    <div class="gallery__header">
      <div class="gallery__topbar">
        <button class="gallery__back-btn" @click="$emit('back')" aria-label="返回">
          ← 
        </button>
        <h2 class="gallery__title">全部职场人格</h2>
        <span class="gallery__count">{{ types.length }} 种</span>
      </div>
    </div>

    <div class="gallery__grid">
      <div
        v-for="t in types"
        :key="t.code"
        class="gallery__card"
        @click="$emit('select', t.code)"
      >
        <img
          v-if="avatarSrc(t.code) && !failedAvatars[t.code]"
          :src="avatarSrc(t.code)"
          :alt="t.code"
          class="gallery__card-avatar"
          @error="failedAvatars[t.code] = true"
        />
        <span v-else class="gallery__card-emoji">{{ t.emoji }}</span>
        <p class="gallery__card-code">{{ t.code }}</p>
        <p class="gallery__card-cn">{{ t.cn }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { TYPE_LIBRARY, NORMAL_TYPES } from '../data/types.js'

defineEmits(['back', 'select'])

const failedAvatars = reactive({})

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

// 只展示 34 种常规人格，不含 YI-01 和 HAHA
const types = NORMAL_TYPES.map(n => TYPE_LIBRARY[n.code])

function avatarSrc(code) {
  const key = AVATAR_MAP[code]
  return key ? `./avatars/${key}.webp` : ''
}
</script>
