/**
 * WBTI 计算引擎
 * 复刻 SBTI 的 L/M/H + 曼哈顿距离匹配算法
 */

import { dimensionOrder } from '../data/dimensions.js'
import { questions, INTERN_TRIGGER_ID } from '../data/questions.js'
import { TYPE_LIBRARY, NORMAL_TYPES } from '../data/types.js'

/** 原始分 → 等级（支持单题/双题模式） */
function sumToLevel(score, questionCount) {
  if (questionCount <= 1) {
    // 单题模式：1→L, 2→M, 3→H
    if (score <= 1) return 'L'
    if (score === 2) return 'M'
    return 'H'
  }
  // 双题模式：2-6 range
  if (score <= 3) return 'L'
  if (score === 4) return 'M'
  return 'H'
}

/** L/M/H → 数值 */
function levelNum(level) {
  return { L: 1, M: 2, H: 3 }[level]
}

/** 将 pattern 字符串解析为等级数组 */
function parsePattern(pattern) {
  return pattern.replace(/-/g, '').split('')
}

/** 检测是否触发隐藏人格 YI-01 */
function isInternTriggered(answers) {
  return answers[INTERN_TRIGGER_ID] === 1
}

/**
 * 主计算函数
 * @param {Object} answers - { questionId: selectedValue }
 * @returns {Object} 完整计算结果
 */
export function computeResult(answers) {
  // 1. 计算每个维度的原始分
  const rawScores = {}
  dimensionOrder.forEach(dim => { rawScores[dim] = 0 })

  questions.forEach(q => {
    const val = answers[q.id]
    if (val !== undefined) {
      rawScores[q.dim] += Number(val)
    }
  })

  // 2. 统计每维度实际答题数量
  const dimCounts = {}
  dimensionOrder.forEach(dim => { dimCounts[dim] = 0 })
  questions.forEach(q => {
    if (answers[q.id] !== undefined) dimCounts[q.dim]++
  })

  // 3. 原始分 → L/M/H 等级
  const levels = {}
  Object.entries(rawScores).forEach(([dim, score]) => {
    levels[dim] = sumToLevel(score, dimCounts[dim])
  })

  // 3. 生成用户 15 维向量
  const userVector = dimensionOrder.map(dim => levelNum(levels[dim]))

  // 4. 计算每个常规类型的距离和相似度
  const ranked = NORMAL_TYPES.map(type => {
    const vector = parsePattern(type.pattern).map(levelNum)
    let distance = 0
    let exact = 0

    for (let i = 0; i < vector.length; i++) {
      const diff = Math.abs(userVector[i] - vector[i])
      distance += diff
      if (diff === 0) exact += 1
    }

    const similarity = Math.max(0, Math.round((1 - distance / 42) * 100))

    return {
      ...type,
      ...TYPE_LIBRARY[type.code],
      distance,
      exact,
      similarity
    }
  }).sort((a, b) => {
    if (a.distance !== b.distance) return a.distance - b.distance
    if (b.exact !== a.exact) return b.exact - a.exact
    return b.similarity - a.similarity
  })

  const bestNormal = ranked[0]
  const internTriggered = isInternTriggered(answers)

  // 5. 确定最终类型
  let finalType
  let modeKicker = '你的职场主人格'
  let badge = `匹配度 ${bestNormal.similarity}% · 精准命中 ${bestNormal.exact}/21 维`
  let sub = '维度命中度较高，当前结果可视为你的第一职场人格画像。'
  let special = false
  let secondaryType = null

  if (internTriggered) {
    // 隐藏人格：新人王
    finalType = TYPE_LIBRARY['YI-01']
    secondaryType = bestNormal
    modeKicker = '🌱 隐藏人格已激活'
    badge = '匹配度 100% · 纯净灵魂因子已接管系统'
    sub = '系统检测到未被社会毒打的纯净灵魂，已跳过常规人格审判。'
    special = true
  } else if (bestNormal.similarity < 60) {
    // 兜底人格：傻乐者
    finalType = TYPE_LIBRARY['HAHA']
    modeKicker = '⚠️ 系统强制兜底'
    badge = `标准人格库最高匹配仅 ${bestNormal.similarity}%`
    sub = '标准人格库对你的职场灵魂集体罢工了，系统启动傻乐兜底程序。'
    special = true
  } else {
    finalType = bestNormal
  }

  return {
    rawScores,
    levels,
    ranked,
    bestNormal,
    finalType,
    modeKicker,
    badge,
    sub,
    special,
    secondaryType
  }
}

/**
 * 生成分享文案
 */
export function generateShareText(result) {
  const type = result.finalType
  let text = `🧪 我的WBTI职场人格是：【${type.code}（${type.cn}）】${type.emoji}\n`
  text += `💬 ${type.intro}\n`
  text += `📊 ${result.badge}\n`
  text += `\n快来看看你是哪种职场人格👉 `
  return text
}
