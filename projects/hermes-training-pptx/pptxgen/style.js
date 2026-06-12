/**
 * style.js — Hermes 培训 PPT 风格定义（腾讯蓝 · 浅底）
 *
 * 内容 / 样式 分离：本文件只定义"长什么样"（配色 / 字体 / 尺寸 / 间距）。
 * 内容来自 outline.md；构建逻辑在 build-session-01.js。
 *
 * 要换配色 / 字体，只改本文件。
 */

const STYLE = {
  name: 'tencent-blue-light',
  label: '腾讯蓝 · 浅底',

  // ===== 配色 =====
  color: {
    // 主色（腾讯蓝）
    PRIMARY:      '0052D9',   // 腾讯蓝
    PRIMARY_DARK: '003CAB',   // 深一档（封面渐变下端 / 强调）
    PRIMARY_LITE: 'E6EEFB',   // 极浅蓝（卡片底 / 高亮区）
    PRIMARY_SOFT: 'CCDCF7',   // 浅蓝（边框 / 分隔）

    // 背景
    BG_LIGHT:  'FFFFFF',      // 内容页主底
    BG_GRAY:   'F4F6FA',      // 浅灰区块底
    BG_DARK:   '0A1B3D',      // 封面 / 封底深蓝底
    BG_DARK_2: '13265A',      // 深底渐变上端

    // 文字
    TEXT_TITLE: '1A2233',     // 标题深色
    TEXT_BODY:  '3D4759',     // 正文
    TEXT_MUTED: '6B7689',     // 次要
    TEXT_DIM:   '9AA3B2',     // 弱化 / 页码
    TEXT_ON_DARK:      'FFFFFF',
    TEXT_ON_DARK_MUTED:'B9C5E0',

    // 语义强调
    GREEN:  '00A870',         // 通过 / 放心用
    AMBER:  'F5A623',         // 提醒
    RED:    'E34D59',         // 边界 / 必须复核
    CYAN:   '0ABAB5',         // 辅助点缀
    PURPLE: '6457F9',         // 辅助点缀

    WHITE: 'FFFFFF',
    BLACK: '000000',
  },

  // ===== 字体 =====
  font: {
    TITLE: '微软雅黑',
    BODY:  '微软雅黑',
    MONO:  'Consolas',
  },

  // ===== 字号（pt）=====
  size: {
    COVER_TITLE: 40,
    COVER_SUB:   18,
    H1:          30,   // 内页主标题
    H2:          20,   // 区块标题
    H3:          15,   // 卡片标题
    BODY:        14,
    SMALL:       12,
    TINY:        10,
    STAT:        54,   // 大数字
  },

  // ===== 版式（inch，LAYOUT_WIDE = 13.333 × 7.5）=====
  layout: {
    W: 13.333,
    H: 7.5,
    MARGIN: 0.7,
    CONTENT_TOP: 1.5,      // 标题区下方内容起点
    TITLE_Y: 0.62,
    SUB_Y: 1.12,
    FOOT_Y: 7.05,
    GAP: 0.3,
  },
};

module.exports = STYLE;
