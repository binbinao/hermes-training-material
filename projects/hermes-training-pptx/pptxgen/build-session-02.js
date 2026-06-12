/**
 * build-session-02.js — 第 2 期完整 31 页（腾讯蓝 · 浅底）
 *
 * 内容取自 outline.md（session-02 · 文档生产 & 数据流程）。样式 = style.js，组件 = components.js。
 * 用法（推荐）：cd projects/hermes-training-pptx && npm install && npm run build:session-02
 * 或直接：cd projects/hermes-training-pptx && node pptxgen/build-session-02.js output/session-02.pptx
 */

const pptxgen = require('pptxgenjs');
const {
  C, F, SZ, L,
  addFooter, addPageTitle, addCard, addAccentCard, addTag, addNumberCircle,
  addList, addTimeline, addArrow,
} = require('./components');

const pres = new pptxgen();
pres.defineLayout({ name: 'WIDE', width: L.W, height: L.H });
pres.layout = 'WIDE';
pres.author = 'Hermes 培训';
pres.title = '文档生产 & 数据流程 · 第 2 期';

const TOTAL = 31;
const CW = L.W - 2 * L.MARGIN; // 内容宽

// 通用：内容页底（浅）
function page(section, num) {
  const s = pres.addSlide();
  s.background = { color: C.BG_LIGHT };
  addFooter(s, pres, { section, page: num, total: TOTAL });
  return s;
}
// 深色页底（封面 / 过渡 / 封底）
function darkPage() {
  const s = pres.addSlide();
  s.background = { color: C.BG_DARK };
  return s;
}
function orbs(s) {
  s.addShape('oval', { x: L.W - 3.2, y: -1.4, w: 4.2, h: 4.2, fill: { color: C.PRIMARY, transparency: 72 }, line: { type: 'none' } });
  s.addShape('oval', { x: -1.6, y: L.H - 2.6, w: 3.6, h: 3.6, fill: { color: C.PURPLE, transparency: 80 }, line: { type: 'none' } });
}
// 三列色卡（痛点 / 方案 / 效果 等通用）
function threeBlocks(s, top, blocks, bodyH) {
  const colW = (CW - 0.6) / 3;
  blocks.forEach((b, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: bodyH, accent: b.color, fill: b.bg, line: b.line });
    addTag(s, { x: x + 0.25, y: top + 0.22, text: b.tag, color: C.WHITE, bg: b.color, w: b.tagW || 1.0 });
    s.addText(
      b.lines.map((t) => ({ text: t, options: { breakLine: true, paraSpaceAfter: 4 } })),
      { x: x + 0.3, y: top + 0.78, w: colW - 0.6, h: bodyH - 1.05, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, valign: 'top', lineSpacingMultiple: 1.25, margin: 0 },
    );
  });
}

// ============================================================
// 段 1 · 封面 + 课程地图（页 1-2）
// ============================================================

// P01 封面
(function () {
  const s = darkPage();
  s.addShape('rect', { x: 0, y: 0, w: L.W, h: 3.0, fill: { color: C.BG_DARK_2 }, line: { type: 'none' } });
  orbs(s);
  addTag(s, { x: L.MARGIN, y: 1.2, text: '第 2 期 · 共 4 期', color: C.WHITE, bg: C.PRIMARY, w: 2.3, h: 0.4 });
  s.addText([
    { text: '文档生产', options: { color: '5B8DEF' } },
    { text: ' & ', options: { color: C.TEXT_ON_DARK } },
    { text: '数据流程', options: { color: '5B8DEF' } },
  ], { x: L.MARGIN, y: 2.05, w: 11, h: 1.0, fontFace: F.TITLE, fontSize: SZ.COVER_TITLE, bold: true, align: 'left', valign: 'middle', margin: 0 });
  s.addText('从"看懂材料"到"自己写出专业文档"', { x: L.MARGIN, y: 3.05, w: 11, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
  const pts = [
    ['承接上期三招 · 再加两把新武器', '从"读"升级到"写"'],
    ['5 个现场 Demo + 2 次课堂练习', '动手为主、当场上手'],
    ['全程不写代码', '中文说人话就行'],
  ];
  const cw = 3.62, gap = 0.32, cy = 4.25, ch = 1.3;
  pts.forEach((p, i) => {
    const x = L.MARGIN + i * (cw + gap);
    s.addShape('roundRect', { x, y: cy, w: cw, h: ch, rectRadius: 0.08, fill: { color: C.BG_DARK_2 }, line: { color: '2B3E70', width: 1 } });
    s.addShape('rect', { x: x + 0.25, y: cy + 0.3, w: 0.06, h: 0.7, fill: { color: '5B8DEF' }, line: { type: 'none' } });
    s.addText(p[0], { x: x + 0.45, y: cy + 0.22, w: cw - 0.65, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_ON_DARK, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: x + 0.45, y: cy + 0.72, w: cw - 0.65, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  s.addText('每周三 19:00 – 20:30   ·   共 4 期   ·   讲师 + 助教全程答疑', { x: L.MARGIN, y: 6.3, w: 11, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// P02 课程地图定位 + 上期回顾
(function () {
  const s = page('封面 + 课程地图 · 1.5 min', 2);
  addPageTitle(s, '你现在在第 2 期 · 上期你带走了什么', '上期学会"读"（消费信息），这期学"写"（生产内容）');
  // 上半：4 期路径
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP - 0.05, w: CW, current: 1, done: 0 });
  // 下半：S1 三招复习
  const ry = 4.45;
  s.addText('上期三招复习', { x: L.MARGIN, y: ry, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const moves = [
    ['①', '长文档摘要', '30 页 → 1 页要点', C.PRIMARY],
    ['②', '会议纪要', '录音 → 决策清单', C.CYAN],
    ['③', '知识库问答', '自然语言问、秒级回答带出处', C.PURPLE],
  ];
  const colW = (CW - 0.6) / 3, ch = 1.2;
  moves.forEach((m, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: ry + 0.45, w: colW, h: ch, accent: m[3], fill: C.WHITE });
    s.addText(m[0], { x: x + 0.25, y: ry + 0.55, w: 0.6, h: ch - 0.2, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: m[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(m[1], { x: x + 0.85, y: ry + 0.55, w: colW - 1.05, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(m[2], { x: x + 0.85, y: ry + 0.97, w: colW - 1.05, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  s.addText('上期学会"读"（消费信息），这期学"写"（生产内容）——能力的反向操作。', { x: L.MARGIN, y: ry + 1.75, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 2 · 引子 · 为什么需要"写"的能力（页 3-4）
// ============================================================

// P03 写文档的痛点
(function () {
  const s = page('引子 · 写文档的痛点 · 3 min', 3);
  addPageTitle(s, '你上周花多少时间在"写"上？', '4 个高频痛点场景，对号入座');
  const top = L.CONTENT_TOP;
  const pains = [
    ['周报 / 月报', '数据散落在 N 个群和表里，复制粘贴拼半天，每周重复一次', C.RED],
    ['方案 PPT', '有思路但排版耗时，一页磨半小时，逻辑还容易乱', C.AMBER],
    ['会议纪要后动作', '纪要写了，但待办没跟进、格式每人一套', C.CYAN],
    ['多源数据汇总', 'Excel + PDF + 截图 + 聊天记录，人工对齐到崩溃', C.PURPLE],
  ];
  const colW = (CW - 0.4) / 2, ch = 1.5;
  pains.forEach((p, i) => {
    const r = Math.floor(i / 2), col = i % 2;
    const x = L.MARGIN + col * (colW + 0.4);
    const y = top + r * (ch + 0.3);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: p[2], fill: C.WHITE });
    s.addText(p[0], { x: x + 0.3, y: y + 0.2, w: colW - 0.6, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: p[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: x + 0.3, y: y + 0.72, w: colW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 2 * ch + 0.5;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '不是不会写，是"搭架子 + 填内容 + 排版格式"这三件事太耗时间。', options: { bold: true, color: C.TEXT_TITLE, breakLine: true } },
    { text: '写文档真正费时的不是"写"，是"组织"，而组织恰恰是 AI 最擅长的。', options: { italic: true, color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
})();

// P04 本期目标：两把新武器
(function () {
  const s = page('引子 · 本期目标 · 1.5 min', 4);
  addPageTitle(s, '本期你将掌握的两把武器', '从"省时间"（上期）升级到"省脑子"（本期）');
  const top = L.CONTENT_TOP;
  const weapons = [
    ['武器 一', '文档生产引擎', '周报 / 方案 / PPT 大纲 / 邮件 / 通知，从零产出结构化文档', C.PRIMARY],
    ['武器 二', '数据流程助手', '多源数据清洗 / 格式转换 / 对比分析 / 图表描述生成', C.CYAN],
  ];
  const cw2 = (CW - 0.5) / 2, ch = 3.0;
  weapons.forEach((w, i) => {
    const x = L.MARGIN + i * (cw2 + 0.5);
    addAccentCard(s, { x, y: top, w: cw2, h: ch, accent: w[3], fill: C.WHITE });
    addTag(s, { x: x + 0.3, y: top + 0.3, text: w[0], color: C.WHITE, bg: w[3], w: 1.4, h: 0.4 });
    s.addText(w[1], { x: x + 0.3, y: top + 0.85, w: cw2 - 0.6, h: 0.7, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(w[2], { x: x + 0.3, y: top + 1.65, w: cw2 - 0.6, h: 1.2, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });
  });
  const ty = top + ch + 0.3;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.7, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([
    { text: '它帮你把"搭架子"和"对齐数据"全包了——', options: { color: C.TEXT_BODY } },
    { text: '前半场练"写文档"，后半场练"理数据"，最后教你怎么把两者组合成一套工作流。', options: { bold: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 3 · 概念区 · 文档生产能力（页 5-10）
// ============================================================

// P05 文档生产的本质：结构化指令
(function () {
  const s = page('概念区 · 文档生产 · 2 min', 5);
  addPageTitle(s, 'Hermes 写文档 ≠ 它瞎写', '文档质量 = 你给的输入质量，不是 AI 的智商问题');
  const top = L.CONTENT_TOP;
  // 核心公式
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 1.0, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '你的领域知识', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H2 } },
    { text: '  +  ', options: { color: C.TEXT_MUTED, fontSize: SZ.H2 } },
    { text: 'Hermes 的文字能力', options: { bold: true, color: C.CYAN, fontSize: SZ.H2 } },
    { text: '  =  ', options: { color: C.TEXT_MUTED, fontSize: SZ.H2 } },
    { text: '专业文档', options: { bold: true, color: C.GREEN, fontSize: SZ.H2 } },
  ], { x: L.MARGIN, y: top, w: CW, h: 1.0, fontFace: F.TITLE, align: 'center', valign: 'middle', margin: 0 });
  // 对比 ❌ vs ✅
  const cy = top + 1.3, colW = (CW - 0.5) / 2, ch = 2.0;
  addAccentCard(s, { x: L.MARGIN, y: cy, w: colW, h: ch, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
  addTag(s, { x: L.MARGIN + 0.25, y: cy + 0.22, text: '❌ 错误打开方式', color: C.RED, bg: C.WHITE, w: 2.4 });
  s.addText('"帮我写个周报"', { x: L.MARGIN + 0.3, y: cy + 0.78, w: colW - 0.6, h: 0.5, fontFace: F.MONO, fontSize: SZ.BODY, italic: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
  s.addText('→ 输出空洞、套话连篇、还得大改', { x: L.MARGIN + 0.3, y: cy + 1.3, w: colW - 0.6, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });

  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: cy, w: colW, h: ch, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: cy + 0.22, text: '✅ 正确打开方式', color: C.GREEN, bg: C.WHITE, w: 2.4 });
  s.addText('给背景 + 给模板 + 给数据源 + 给要求', { x: rx + 0.3, y: cy + 0.78, w: colW - 0.6, h: 0.5, fontFace: F.MONO, fontSize: SZ.BODY, color: C.GREEN, align: 'left', valign: 'middle', margin: 0 });
  s.addText('→ 输出 80 分可用初稿', { x: rx + 0.3, y: cy + 1.3, w: colW - 0.6, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });

  // 金句
  const ty = cy + ch + 0.25;
  s.addText('"Hermes 是文案高手，但你得当主编——它负责把字写漂亮，你负责定方向、把关事实。"', { x: L.MARGIN, y: ty, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0 });
})();

// P06 文档类型 × Prompt 策略矩阵
(function () {
  const s = page('概念区 · 文档生产 · 3 min', 6);
  addPageTitle(s, '不同文档，不同打法', '4 类高频文档的应对策略——先想清楚"是什么、给谁看"');
  const rows = [
    ['文档类型', '关键输入', 'Hermes 的角色', '输出质量关键'],
    ['工作周报 / 月报', '本周做了什么 + 数据 + 下周计划', '信息组织者', '数据准确性'],
    ['方案 / 建议书', '目标受众 + 背景约束 + 核心论点', '逻辑架构师', '结构完整性'],
    ['PPT 大纲', '核心 message + 页数约束 + 听众层级', '叙事设计师', '页面节奏'],
    ['邮件 / 通知', '收件人 + 目的 + 语气偏好', '沟通顾问', '得体度'],
  ];
  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) return { text: cell, options: { fill: { color: C.PRIMARY }, color: C.WHITE, bold: true, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
    const isKey = ci === 0;
    return { text: cell, options: { fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE }, color: isKey ? C.PRIMARY : C.TEXT_BODY, bold: isKey, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } };
  }));
  s.addTable(tableData, { x: L.MARGIN, y: L.CONTENT_TOP, w: CW, colW: [2.6, 4.0, 2.7, 2.63], rowH: [0.55, 0.62, 0.62, 0.62, 0.62], fontFace: F.BODY, border: { type: 'solid', color: C.PRIMARY_SOFT, pt: 0.5 }, margin: [3, 12, 3, 14] });
  const ty = L.CONTENT_TOP + 0.55 + 0.62 * 4 + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.7, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  s.addText([
    { text: '读法：', options: { bold: true, color: C.CYAN } },
    { text: '先想清楚"这是什么文档、给谁看"，再决定喂什么、要什么——给它定个角色，输出风格立刻对路。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// P07 高质量 Prompt 四要素
(function () {
  const s = page('概念区 · 文档生产 · 2.5 min', 7);
  addPageTitle(s, '写好文档 prompt 的四个要素', '一个可套用的万能框架——本期最核心的一页，建议截图');
  const top = L.CONTENT_TOP;
  const four = [
    ['①', '角色定义', '定身份、定专业度', '"你是一名资深售前工程师，熟悉云计算产品线……"', C.PRIMARY],
    ['②', '结构要求', '定骨架', '"按以下章节输出：背景 → 方案架构 → 对比分析 → 建议……"', C.CYAN],
    ['③', '数据 / 素材', '喂事实，避免它瞎编', '"附上以下原始数据 / 链接 / 截图……"', C.PURPLE],
    ['④', '约束条件', '定边界', '"不超过 2 页 / 语气正式 / 用中文 / 标注数据来源"', C.GREEN],
  ];
  const colW = (CW - 0.6) / 2, ch = 1.45;
  four.forEach((f, i) => {
    const r = Math.floor(i / 2), col = i % 2;
    const x = L.MARGIN + col * (colW + 0.3);
    const y = top + r * (ch + 0.25);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: f[4], fill: C.WHITE });
    s.addText(f[0], { x: x + 0.25, y: y + 0.18, w: 0.55, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: f[4], align: 'left', valign: 'middle', margin: 0 });
    s.addText(f[1], { x: x + 0.85, y: y + 0.18, w: 2.5, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(f[2], { x: x + 3.4, y: y + 0.18, w: colW - 3.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'right', valign: 'middle', margin: 0 });
    s.addText(f[3], { x: x + 0.3, y: y + 0.72, w: colW - 0.6, h: ch - 0.85, fontFace: F.MONO, fontSize: SZ.SMALL, italic: true, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 2 * ch + 0.45;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '经验值：', options: { bold: true, color: C.AMBER } },
    { text: '四要素齐全 → 输出可用率 80%+；缺一个 → 返工概率翻倍。', options: { bold: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P08 文档生产的 3 个常见坑
(function () {
  const s = page('概念区 · 文档生产 · 2.5 min', 8);
  addPageTitle(s, '新手最容易踩的 3 个坑', '好文档是"调"出来的，不是"求"出来的');
  const top = L.CONTENT_TOP;
  const pits = [
    ['坑 1', '不给背景直接要结果', '❌ "写个项目总结" → 空话套话', '✅ "这是 XX 项目，目标是…，我负责…，写一份给领导看的总结"'],
    ['坑 2', '不审就发', '人名 / 数字 / 术语可能出错', '对外文档尤其危险，签字前必须过一遍'],
    ['坑 3', '一次成型执念', '别指望一句话出完美稿', '正确姿势：先出骨架 → 补内容 → 精修，迭代 2-3 轮'],
  ];
  const ch = 1.4, gap = 0.2;
  pits.forEach((p, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: C.RED, fill: C.WHITE });
    addTag(s, { x: L.MARGIN + 0.3, y: y + 0.2, text: p[0], color: C.WHITE, bg: C.RED, w: 0.9 });
    s.addText(p[1], { x: L.MARGIN + 1.35, y: y + 0.18, w: 5.0, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[2], { x: L.MARGIN + 1.35, y: y + 0.7, w: CW - 1.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[3], { x: L.MARGIN + 1.35, y: y + 1.02, w: CW - 1.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.GREEN, align: 'left', valign: 'middle', margin: 0 });
  });
})();

// P09 Demo 预热：准备你的"写作素材包"
(function () {
  const s = page('概念区 · Demo 预热 · 2 min', 9);
  addPageTitle(s, '动手前 · 准备素材包', '素材包准备得越齐，prompt 写得越快、初稿质量越高');
  const top = L.CONTENT_TOP;
  addCard(s, { x: L.MARGIN, y: top, w: CW, h: 3.5, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText('5 项自检清单', { x: L.MARGIN + 0.3, y: top + 0.2, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const items = [
    '本次要写的文档类型？（周报 / 方案 / 邮件 / 通知）',
    '目标读者是谁？（领导 / 客户 / 同事 / 跨团队）',
    '有哪些现成素材？（数据 / 链接 / 旧版本 / 参考模板）',
    '必须包含 / 绝不能出现的内容？',
    '格式和篇幅要求？（页数 / 字数 / 语气）',
  ];
  const lh = 0.55;
  items.forEach((it, i) => {
    const y = top + 0.7 + i * lh;
    s.addShape('rect', { x: L.MARGIN + 0.4, y: y + 0.07, w: 0.3, h: 0.3, fill: { color: C.WHITE }, line: { color: C.PRIMARY, width: 1.5 } });
    s.addText(`${i + 1}.`, { x: L.MARGIN + 0.85, y, w: 0.4, h: lh, fontFace: F.TITLE, fontSize: SZ.BODY, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
    s.addText(it, { x: L.MARGIN + 1.25, y, w: CW - 1.6, h: lh, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });
  });
  const ty = top + 3.7;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  s.addText([
    { text: '互动：', options: { bold: true, color: C.CYAN } },
    { text: '请花 30 秒想一个自己最近要写的文档，对照清单在脑子里过一遍——这一步是为后面课堂练习做铺垫。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// P10 文档生产小结过渡
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('文档生产 · 一句话总结', { x: 0, y: 1.7, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  s.addText('给足背景和结构，Hermes 能写出 80 分的初稿', { x: 0, y: 2.4, w: L.W, h: 0.7, fontFace: F.TITLE, fontSize: 32, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('你是那加 20 分的主编', { x: 0, y: 3.15, w: L.W, h: 0.7, fontFace: F.TITLE, fontSize: 32, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  // 三个标签
  const tags = [['角色', C.PRIMARY], ['结构', C.CYAN], ['素材', C.PURPLE], ['约束', C.GREEN]];
  const tw = 1.8, gap = 0.3, totalW = tw * 4 + gap * 3, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 4.4, w: tw, h: 0.7, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: t[1], width: 1.5 } });
    s.addText(t[0], { x, y: 4.4, w: tw, h: 0.7, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: t[1], align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('接下来用 3 个真实 Demo 把四要素框架跑一遍，再进入数据处理能力。', { x: 0, y: 5.6, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: '概念区收束 · 转场实操', page: 10, total: TOTAL, onDark: true });
})();

// ============================================================
// 段 4 · 实操区 · 文档生产 Demo（页 11-16）
// ============================================================

// Demo 演示页（含场景 + 现场 Prompt + 输出 + 看点）
function demoPromptSlide(num, title, sub, scenario, prompt, outLabel, outItems, watch, section) {
  const s = page(section, num);
  addPageTitle(s, title, sub);
  const top = L.CONTENT_TOP;
  // 场景
  addCard(s, { x: L.MARGIN, y: top, w: CW, h: 0.7, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([
    { text: '场景：', options: { bold: true, color: C.PRIMARY } },
    { text: scenario, options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  // Prompt + 输出 双栏
  const py = top + 0.95, colW = (CW - 0.5) / 2, bodyH = 3.4;
  addAccentCard(s, { x: L.MARGIN, y: py, w: colW, h: bodyH, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  addTag(s, { x: L.MARGIN + 0.25, y: py + 0.22, text: '现场 Prompt', color: C.CYAN, bg: C.WHITE, w: 1.7 });
  s.addText(prompt, { x: L.MARGIN + 0.3, y: py + 0.78, w: colW - 0.6, h: bodyH - 1.0, fontFace: F.MONO, fontSize: SZ.SMALL, color: C.TEXT_TITLE, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });

  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: py, w: colW, h: bodyH, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: py + 0.22, text: outLabel, color: C.GREEN, bg: C.WHITE, w: 2.1 });
  addList(s, { x: rx + 0.35, y: py + 0.85, w: colW - 0.7, h: bodyH - 1.0, mark: 'tick', items: outItems, spaceAfter: 8, size: SZ.SMALL });

  // 看点
  const ty = py + bodyH + 0.2;
  s.addText([
    { text: '看点：', options: { bold: true, color: C.PRIMARY } },
    { text: watch, options: { color: C.TEXT_MUTED } },
  ], { x: L.MARGIN, y: ty, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
}

// P11 Demo 1 · 零素材 → 工作周报
demoPromptSlide(11, 'Demo 1 · 从零开始写一份工作周报', '现场演示 · 哪怕只给关键词，也能补全成完整周报',
  '周五下午要交周报，本周做了 A / B / C 三件事，手头只有零散记忆',
  '"你是我的工作助理。我本周做了三件事：① 完成了 X 模块需求评审 ② 跟进了 Y 客户的方案 ③ 修复了 Z 个线上问题。请按【本周完成 / 进行中 / 遇到的问题 / 下周计划 / 需要支持】五部分输出周报，语气简洁专业，每条一句话。"',
  '结构化周报', ['本周完成 · 3 项', '进行中 · 1 项', '遇到的问题 · 1 项', '下周计划 · 4 项', '需要支持 · 1 项'],
  '邀请 1 位学员现场提供本周关键词，当场生成。重点演示——零素材也能出完整周报，关键是结构。', '实操区 · Demo · 5 min');

// P12 Demo 2 · 粗糙想法 → 方案 PPT 大纲
demoPromptSlide(12, 'Demo 2 · 一个想法变成 15 页 PPT 大纲', '现场演示 · 它帮你解决的不是"写字"，是"谋篇布局"',
  '下周一要给领导汇报方案，脑子里只有核心思路，没有 PPT',
  '"你是一名方案叙事设计师。我要给部门领导汇报【XX 提效方案】，核心论点是\'用 AI 把文档生产时间砍掉一半\'。请输出一份 15 页 PPT 大纲，听众是决策层、汇报时长 20 分钟、决策导向。每页给出标题 + 3 个要点 + 建议的呈现形式。"',
  '15 页大纲（节选）', ['封面 + 议程 · 标题页', '现状痛点 · 数据 + 案例', '方案架构 · 流程图', '收益预估 · 对比图', '风险与控制 · 表格', '落地路径 · 时间轴', '..... 共 15 页'],
  'Hermes 给出的"叙事逻辑"（痛点→方案→收益→风险→落地）往往比临时想的更完整。', '实操区 · Demo · 6 min');

// P13 Demo 3 · 散乱信息 → 正式通知 / 邮件
demoPromptSlide(13, 'Demo 3 · 把"群里说的"变成正式通知', '现场演示 · 同一份草稿，改一句"换语气" → 风格立刻切换',
  '会上讨论了一堆决定，需要在企微 / 邮件发一份正式通知（输入：会议要点草稿）',
  '"把以下会议要点整理成一封正式通知邮件。收件人是全体项目组，目的是同步本次会议的 3 项决定和分工，语气正式但不官僚，结尾给出明确的行动项和截止日期。"',
  '正式通知邮件', ['标题', '正文（背景 / 决定 / 分工）', '行动项清单 + 截止日期', '建议抄送列表'],
  '现场演示"换语气"——把"语气改成更轻松的群公告"，同一份草稿瞬间切换风格。', '实操区 · Demo · 4 min');

// P14 文档生产 Demo 总结
(function () {
  const s = page('实操区 · Demo 总结 · 2 min', 14);
  addPageTitle(s, '三个 Demo 的共同规律', '从无到有出初稿，精修和把关是你的活');
  const top = L.CONTENT_TOP;
  const laws = [
    ['规律 1', '垃圾进垃圾出', '素材越具体，初稿越可用', C.PRIMARY],
    ['规律 2', '先结构后内容', '先让它出骨架，再填肉，别指望一步到位', C.CYAN],
    ['规律 3', '0→60 靠它，60→90 靠你', 'Hermes 擅长从无到有，精修和把关是你的活', C.PURPLE],
  ];
  const colW = (CW - 0.6) / 3, ch = 2.6;
  laws.forEach((law, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: law[3], fill: C.WHITE });
    addNumberCircle(s, { x: x + colW / 2 - 0.35, y: top + 0.35, d: 0.7, fill: law[3], text: i + 1, size: SZ.H2 });
    s.addText(law[1], { x: x + 0.25, y: top + 1.2, w: colW - 0.5, h: 0.55, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'center', valign: 'middle', margin: 0 });
    s.addText(law[2], { x: x + 0.3, y: top + 1.85, w: colW - 0.6, h: 0.6, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'center', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + ch + 0.35;
  s.addText('那 60 分怎么提到 80 分？——下一页揭晓。', { x: L.MARGIN, y: ty, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0 });
})();

// P15 进阶技巧：迭代优化一轮
(function () {
  const s = page('实操区 · 进阶技巧 · 3 min', 15);
  addPageTitle(s, '进阶 · 如何把 60 分初稿提到 80 分', '把它当同事——不满意就说哪里不对，它会改，而且改得很快');
  const top = L.CONTENT_TOP;
  // 第一步 · 诊断
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 0.85, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '第一步 · 诊断问题：', options: { bold: true, color: C.PRIMARY } },
    { text: '太长 / 太短 / 缺数据 / 语气不对 / 结构混乱', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  // 第二步 · 精准追加指令
  const sy = top + 1.05;
  addCard(s, { x: L.MARGIN, y: sy, w: CW, h: 2.4, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText('第二步 · 精准追加指令（可直接套用）', { x: L.MARGIN + 0.3, y: sy + 0.15, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.CYAN, align: 'left', valign: 'middle', margin: 0 });
  const cmds = [
    '"第 3 段太长了，压缩到 3 行以内"',
    '"补充 XX 方面的数据，没有就标注 \'待补充\'"',
    '"语气改得更正式 / 更口语"',
    '"把这部分改成表格"',
  ];
  const cw2 = (CW - 0.9) / 2;
  cmds.forEach((cmd, i) => {
    const r = Math.floor(i / 2), col = i % 2;
    const x = L.MARGIN + 0.3 + col * (cw2 + 0.3);
    const y = sy + 0.6 + r * 0.85;
    s.addShape('roundRect', { x, y, w: cw2, h: 0.7, rectRadius: 0.06, fill: { color: C.WHITE }, line: { color: C.CYAN, width: 1 } });
    s.addText(cmd, { x: x + 0.15, y, w: cw2 - 0.3, h: 0.7, fontFace: F.MONO, fontSize: SZ.SMALL, italic: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
  });
  // 实际案例 · V1 → V2 → V3
  const vy = sy + 2.6;
  s.addText('实际案例：周报 V1（流水账）→ V2（加结构）→ V3（补数据 · 精修语气）', { x: L.MARGIN, y: vy, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const versions = [['V1', '流水账', C.RED], ['V2', '加了结构', C.AMBER], ['V3', '补数据 · 精修', C.GREEN]];
  const colW2 = (CW - 1.2) / 3;
  versions.forEach((v, i) => {
    const x = L.MARGIN + i * (colW2 + 0.6);
    addAccentCard(s, { x, y: vy + 0.45, w: colW2, h: 0.7, accent: v[2], fill: C.WHITE });
    s.addText(v[0], { x: x + 0.3, y: vy + 0.45, w: 0.8, h: 0.7, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: v[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(v[1], { x: x + 1.0, y: vy + 0.45, w: colW2 - 1.1, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });
    if (i < 2) addArrow(s, { x: x + colW2 + 0.1, y: vy + 0.45 + 0.35, size: 24 });
  });
})();

// P16 课堂练习：现场出一份文档
(function () {
  const s = page('实操区 · 课堂练习 · 5 min', 16);
  addPageTitle(s, '练习 · 5 分钟写一份文档初稿', '本期第一个"真动手"环节——计时 5 分钟');
  const top = L.CONTENT_TOP;
  s.addText('练习任务（三选一）', { x: L.MARGIN, y: top, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const tasks = [
    ['A', '本月工作总结', '用你自己的真实工作清单', C.PRIMARY],
    ['B', '跨部门协作方案 PPT 大纲', '用你手头的真实思路', C.CYAN],
    ['C', '会议记录 → 正式通知', '把一段会议记录整理成正式通知', C.PURPLE],
  ];
  const colW = (CW - 0.6) / 3, ch = 2.0;
  tasks.forEach((t, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    const y = top + 0.5;
    addAccentCard(s, { x, y, w: colW, h: ch, accent: t[3], fill: C.WHITE });
    s.addText(t[0], { x: x + 0.3, y: y + 0.25, w: 0.8, h: 0.7, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: t[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[1], { x: x + 1.05, y: y + 0.3, w: colW - 1.25, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(t[2], { x: x + 0.3, y: y + 1.1, w: colW - 0.6, h: 0.8, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ry = top + 0.5 + ch + 0.35;
  addAccentCard(s, { x: L.MARGIN, y: ry, w: CW, h: 1.3, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText('要求', { x: L.MARGIN + 0.3, y: ry + 0.1, w: CW - 0.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.AMBER, align: 'left', valign: 'middle', margin: 0 });
  addList(s, { x: L.MARGIN + 0.35, y: ry + 0.45, w: CW - 0.7, h: 0.85, mark: 'tick', markColor: C.AMBER, items: [
    '用今天学的"四要素框架"写 prompt',
    '让 Hermes 出初稿 → 至少迭代 1 轮 → 截图',
    '计时：5 分钟（讲师巡视、随机点 1-2 位展示成果）',
  ], size: SZ.SMALL, spaceAfter: 4 });
})();

// ============================================================
// 段 5 · 概念 + 实操区 · 数据流程能力（页 17-23）
// ============================================================

// P17 数据流程的本质
(function () {
  const s = page('概念区 · 数据流程 · 2 min', 17);
  addPageTitle(s, '第二把武器 · 数据流程', '文档生产解决"写不出"，数据处理解决"理不清"');
  const top = L.CONTENT_TOP;
  // 定义卡
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 1.0, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  s.addText([
    { text: '定义：', options: { bold: true, color: C.CYAN } },
    { text: '把"散落各处、格式不一的数据"变成"整齐可用的一张表 / 一份报告"。', options: { bold: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 1.0, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  // 典型场景
  const sy = top + 1.25;
  s.addText('典型场景', { x: L.MARGIN, y: sy, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const scns = [
    ['多 Excel 合并', '部门交多份格式不一的表'],
    ['PDF 表格提取', '扫描件 → 可编辑表格'],
    ['文字报告抠数据', '从段落中提关键指标'],
    ['跨格式统一', 'JSON / Excel / Markdown 互转'],
  ];
  const cw2 = (CW - 0.9) / 4, ch = 1.0;
  scns.forEach((sc, i) => {
    const x = L.MARGIN + i * (cw2 + 0.3);
    addCard(s, { x, y: sy + 0.45, w: cw2, h: ch, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
    s.addText(sc[0], { x: x + 0.2, y: sy + 0.5, w: cw2 - 0.4, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(sc[1], { x: x + 0.2, y: sy + 0.85, w: cw2 - 0.4, h: 0.5, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  // 区别对比
  const cy = sy + 0.45 + ch + 0.35;
  const colW = (CW - 0.4) / 2, ch2 = 1.0;
  addAccentCard(s, { x: L.MARGIN, y: cy, w: colW, h: ch2, accent: C.PRIMARY, fill: C.WHITE });
  s.addText([
    { text: '文档生产', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H3, breakLine: true } },
    { text: '从无到有"创造"', options: { color: C.TEXT_BODY, fontSize: SZ.SMALL } },
  ], { x: L.MARGIN + 0.3, y: cy, w: colW - 0.6, h: ch2, fontFace: F.BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
  addAccentCard(s, { x: L.MARGIN + colW + 0.4, y: cy, w: colW, h: ch2, accent: C.CYAN, fill: C.WHITE });
  s.addText([
    { text: '数据处理', options: { bold: true, color: C.CYAN, fontSize: SZ.H3, breakLine: true } },
    { text: '从乱到治"整理"', options: { color: C.TEXT_BODY, fontSize: SZ.SMALL } },
  ], { x: L.MARGIN + colW + 0.7, y: cy, w: colW - 0.6, h: ch2, fontFace: F.BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
})();

// P18 数据流程能力地图
(function () {
  const s = page('概念区 · 数据流程 · 3 min', 18);
  addPageTitle(s, 'Hermes 能帮你做哪些数据处理？', '6 大能力 + 各一句适用场景');
  const top = L.CONTENT_TOP;
  const caps = [
    ['提取', '从 PDF / 图片 / 网页中抠出表格数据', '把扫描件里的报价表变成可编辑表格', C.PRIMARY],
    ['转换', 'JSON ↔ Excel ↔ Markdown ↔ CSV 互转', '把接口返回的 JSON 变成产品能看的表', C.CYAN],
    ['合并', '多个文件 / 多张表按关键字段拼接', '三个部门的名单按工号合并', C.PURPLE],
    ['清洗', '去重 / 补全 / 标准化 / 标记异常值', '统一"深圳市/深圳/SZ"为一个写法', C.GREEN],
    ['分析辅助', '趋势描述 / 差异标注 / 异常发现', '只描述现象，不做统计推断结论', C.AMBER],
    ['可视化描述', '图表配置建议 / 数据故事脚本', '"这组数据适合折线图，标出 Q3 拐点"', C.RED],
  ];
  const colW = (CW - 0.6) / 3, ch = 1.5;
  caps.forEach((c, i) => {
    const r = Math.floor(i / 3), col = i % 3;
    const x = L.MARGIN + col * (colW + 0.3);
    const y = top + r * (ch + 0.25);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: c[3], fill: C.WHITE });
    s.addText(c[0], { x: x + 0.3, y: y + 0.18, w: colW - 0.6, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: c[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(c[1], { x: x + 0.3, y: y + 0.6, w: colW - 0.6, h: 0.45, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
    s.addText(c[2], { x: x + 0.3, y: y + 1.05, w: colW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.TINY, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  const ty = top + 2 * (ch + 0.25) + 0.1;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
  s.addText([
    { text: '红线提醒：', options: { bold: true, color: C.RED } },
    { text: '"分析辅助"能帮你看趋势，但别让它下"显著相关 / p<0.05"这类统计结论。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// P19 Demo 4 · 3 份 Excel → 1 份汇总报表
demoPromptSlide(19, 'Demo 4 · 多源数据合并与清洗', '现场演示 · 列名不一致它能自动对应、合并单元格能拆开',
  '三个部门交了三份格式不同的 Excel（列名不同 / 顺序不同 / 有合并单元格）',
  '"这是三个部门的项目进度表，格式不统一。请按\'项目编号\'合并成一张总表，统一列为【项目编号 / 项目名 / 负责人 / 进度 / 风险等级】，缺失的字段标注\'缺失\'，合并单元格请拆开。"',
  '统一格式汇总表', ['列名自动对应', '合并单元格已拆开', '缺失字段标注"缺失"而不是瞎填', '风险等级统一口径', '可一键导出 Excel'],
  '格式统一 + 合并逻辑——这是手工最痛、AI 最省事的环节。', '实操区 · Demo · 5 min');

// P20 Demo 5 · PDF 报告 → 数据提取 + 对比
demoPromptSlide(20, 'Demo 5 · 从 PDF 中提取数据并做交叉对比', '现场演示 · 跨文档抽取 + 口径统一 + 自动对比视角',
  '两份友商的产品白皮书 PDF + 我方产品资料，需要对比核心参数',
  '"从这两份产品白皮书中提取【价格 / 性能指标 / 适用场景 / 服务支持】四类参数，和我方产品（附在最后）一起，输出一张三列对比表，并在最后一列标注\'我方的差异与优势\'。"',
  '结构化对比矩阵', ['我方 / 竞品 A / 竞品 B 三列', '价格 / 性能 / 场景 / 服务 四行', '单位口径自动统一', '差异与优势 · 文字说明列', '可直接进 PPT'],
  '提示——提取出的关键数字仍要回原文核对（呼应下一页红线）。', '实操区 · Demo · 4 min');

// P21 数据处理的边界 & 注意事项
(function () {
  const s = page('概念区 · 数据红线 · 2 min', 21);
  addPageTitle(s, '数据处理的红线', '"Hermes 初筛 + 人复核关键值" —— 它干 90% 的体力活，你守住 10% 的关键关');
  const top = L.CONTENT_TOP;
  const lines = [
    ['线 1', '不做统计推断', '不让它说"显著相关 / p<0.05 / 必然导致"这类结论性表述', '它描述现象、你下结论'],
    ['线 2', '数值必须回原文件核对', 'OCR / 提取可能有误差', '关键数字签字前必查'],
    ['线 3', '敏感数据先脱敏', '客户名单 / 薪酬 / 合同金额', '替换成代号再处理'],
  ];
  const ch = 1.05, gap = 0.18;
  lines.forEach((l, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: C.RED, fill: C.WHITE });
    addTag(s, { x: L.MARGIN + 0.3, y: y + 0.2, text: l[0], color: C.WHITE, bg: C.RED, w: 0.9 });
    s.addText(l[1], { x: L.MARGIN + 1.35, y: y + 0.18, w: 4.0, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(l[2], { x: L.MARGIN + 1.35, y: y + 0.62, w: CW - 1.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });
    s.addText(`→ ${l[3]}`, { x: L.MARGIN + 5.5, y: y + 0.18, w: CW - 5.7, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.15;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.7, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  s.addText([
    { text: '最佳实践：', options: { bold: true, color: C.GREEN } },
    { text: '"Hermes 初筛 + 人复核关键值" —— 与上期"用 AI 的边界"一脉相承。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P22 数据 × 文档 联动实战
(function () {
  const s = page('实操区 · 数据×文档联动 · 2 min', 22);
  addPageTitle(s, '当数据处理遇上文档生产', '本期最强组合技 —— 两把武器串起来 = 半自动化的工作流雏形');
  const top = L.CONTENT_TOP;
  // 4 步流程纵向
  const steps = [
    ['原始数据', 'Excel × 3 + PDF × 1', C.PRIMARY],
    ['整齐汇总表', 'Hermes 清洗合并', C.CYAN],
    ['数据洞察要点', 'Hermes 分析描述（3-5 条）', C.PURPLE],
    ['带数据的文档', 'Hermes 填入文档模板（周报 / 月报 / 汇报 PPT）', C.GREEN],
  ];
  const ch = 0.85, gap = 0.18;
  steps.forEach((st, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: st[2], fill: C.WHITE });
    addNumberCircle(s, { x: L.MARGIN + 0.3, y: y + 0.18, d: 0.5, fill: st[2], text: i + 1 });
    s.addText(st[0], { x: L.MARGIN + 1.0, y: y + 0.1, w: 4.5, h: 0.65, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[1], { x: L.MARGIN + 5.6, y: y + 0.1, w: CW - 5.8, h: 0.65, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
    if (i < 3) {
      s.addText('↓', { x: L.MARGIN + 0.45, y: y + ch - 0.05, w: 0.5, h: gap + 0.1, fontFace: F.TITLE, fontSize: 16, bold: true, color: st[2], align: 'center', valign: 'middle', margin: 0 });
    }
  });
  const ty = top + 4 * (ch + gap) + 0.15;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '关键认知：', options: { bold: true, color: C.PRIMARY } },
    { text: '单个能力是"工具"，串起来才是"工作流"——这正是第 3、4 期的预演。', options: { bold: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P23 课堂练习：数据处理小任务
(function () {
  const s = page('实操区 · 课堂练习 · 3 min', 23);
  addPageTitle(s, '练习 · 3 分钟完成一个数据任务', '本期第二个动手环节 · 难度低、求快、建立信心');
  const top = L.CONTENT_TOP;
  s.addText('练习任务（二选一）', { x: L.MARGIN, y: top, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const tasks = [
    ['A', '散乱数据 → 规范表格', '给定一组散乱的项目数据（文本形式），让 Hermes 整理成规范表格', C.PRIMARY],
    ['B', '表格转换 + 计算汇总', '给定一份简单表格，让 Hermes 转换格式并计算汇总指标（求和 / 分组统计）', C.CYAN],
  ];
  const colW = (CW - 0.5) / 2, ch = 2.6;
  tasks.forEach((t, i) => {
    const x = L.MARGIN + i * (colW + 0.5);
    const y = top + 0.5;
    addAccentCard(s, { x, y, w: colW, h: ch, accent: t[3], fill: C.WHITE });
    s.addText(t[0], { x: x + 0.3, y: y + 0.3, w: 0.9, h: 0.8, fontFace: F.TITLE, fontSize: SZ.STAT - 8, bold: true, color: t[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[1], { x: x + 1.2, y: y + 0.35, w: colW - 1.4, h: 0.7, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(t[2], { x: x + 0.3, y: y + 1.4, w: colW - 0.6, h: 1.0, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
  });
  const ry = top + 0.5 + ch + 0.35;
  addAccentCard(s, { x: L.MARGIN, y: ry, w: CW, h: 0.7, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '计时：3 分钟    ', options: { bold: true, color: C.AMBER } },
    { text: '难度低 · 求快 · 让每个人都能成功一次。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ry, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 6 · 案例区（页 24-27）
// ============================================================

// 案例页通用（痛点 / 方案 / 效果 三栏 + 大数字条）
function caseSlide(num, title, sub, blocks, statNum, statTitle, statSub) {
  const s = page('案例区 · 真实场景 · 4 min', num);
  addPageTitle(s, title, sub);
  const top = L.CONTENT_TOP, bodyH = 3.0;
  threeBlocks(s, top, blocks, bodyH);
  const ny = top + bodyH + 0.35;
  s.addShape('roundRect', { x: L.MARGIN, y: ny, w: CW, h: 1.1, rectRadius: 0.1, fill: { color: C.BG_DARK }, line: { type: 'none' } });
  s.addText(statNum, { x: L.MARGIN + 0.4, y: ny, w: 2.6, h: 1.1, fontFace: F.TITLE, fontSize: SZ.STAT, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  s.addText([
    { text: statTitle, options: { bold: true, color: C.TEXT_ON_DARK, fontSize: SZ.H2, breakLine: true } },
    { text: statSub, options: { color: C.TEXT_ON_DARK_MUTED, fontSize: SZ.SMALL } },
  ], { x: L.MARGIN + 3.2, y: ny, w: CW - 3.6, h: 1.1, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });
}

// P24 行业实战 1：车企周报自动化
caseSlide(24, '案例 · 某车企「周报生产线」', '行业实战 · 呼应页 11 的周报 Demo——这家公司全团队都在用', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['每位 PM 手动写周报', '格式五花八门', 'Leader 汇总要 2 小时', '重新整理'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['统一周报模板', 'PM 扔关键词', '→ Hermes 出标准格式', 'Leader 端一键汇总'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['个人写周报 30 → 5 min', 'Leader 汇总 2h → 15 min', '固定 prompt 模板', '= Skill 雏形（埋伏笔）'] },
], '6×', '个人效率提升 6 倍', '固定的 prompt 模板 = 固定的 Skill 雏形——为第 3 期埋伏笔');

// P25 行业实战 2：竞品参数矩阵自动生成
caseSlide(25, '案例 · 某车企「竞品情报自动化」', '行业实战 · 呼应页 20 的 PDF 对比 Demo · 参数口径标准化是 Hermes 的强项', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['每季度竞品分析', '手动从 10+ 份白皮书 / ', '官网 / 新闻摘参数', '对齐口径要 3 天'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['扔全部原始资料', '"提取 XX 参数，', '统一单位，', '输出对比矩阵"'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['3 天 → 半天', '覆盖面 5 家 → 15 家', '单位 / 价格自动统一', '初稿可直接给团队'] },
], '6×', '出活提速 6 倍', '把所有带宽统一成 Gbps、所有价格统一成年费——口径标准化是强项');

// P26 内部实战：售前·多源方案整合
caseSlide(26, '案例 · 我的一天 · 售前工程师', '内部实战 · 这正是"数据×文档联动"（页 22）的真实落地', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['客户要综合方案', '技术团队给了 3 份', '独立文档', '（计算 / 网络 / 安全）'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['扔 3 份文档', '+ 客户背景 + 格式要求', '"整合为：挑战 → 架构 →', '详述 → 报价 → 路线"'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['1 天整合', '→ 2 小时出初稿', '+ 1 小时精修', '= 3 小时完成一份方案'] },
], '1天→3h', '方案整合提速', '数据×文档联动的真实落地——多源资料 → 一份完整方案');

// P27 案例总结：从"一次性使用"到"半自动化"
(function () {
  const s = page('案例区收束 · S2 → S3 钩子 · 3 min', 27);
  addPageTitle(s, '4 个案例的共同升华', '从"一次性使用"到"半自动化"——下一期把它们打包成 Skill');
  const top = L.CONTENT_TOP;
  // 共同模式：固定场景 + 固定 prompt = 半自动化
  const steps = [['固定场景', '反复出现的工作', C.PRIMARY], ['固定 prompt 模板', '每次都用的指令', C.CYAN], ['半自动化流程', '可复用、可分享', C.GREEN]];
  const colW = (CW - 1.2) / 3, ch = 1.4;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.6);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: st[2], fill: C.WHITE });
    s.addText(st[0], { x: x + 0.25, y: top + 0.25, w: colW - 0.5, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: st[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[1], { x: x + 0.25, y: top + 0.8, w: colW - 0.5, h: 0.45, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
    if (i < 2) addArrow(s, { x: x + colW + 0.1, y: top + ch / 2, size: 26 });
  });
  // S3 钩子
  const hy = top + ch + 0.4;
  addAccentCard(s, { x: L.MARGIN, y: hy, w: CW, h: 1.0, accent: C.PURPLE, fill: 'F2F0FF', line: 'D6CFFB' });
  s.addText([
    { text: '第 3 期 钩子：', options: { bold: true, color: C.PURPLE } },
    { text: '如果把这套"反复在用的 prompt 模板"存成一个 Skill，下次一键调用，会怎样？', options: { italic: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: hy, w: CW - 0.6, h: 1.0, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
  // 金句
  const ty = hy + 1.2;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText('"第 1 期你学会了用，第 2 期你用熟练了，第 3 期你要学会——把熟练的东西打包给别人也能用。"',
    { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_TITLE, align: 'center', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 7 · 收尾区（页 28-31）
// ============================================================

// P28 课后作业
(function () {
  const s = page('收尾区 · 作业 · 2 min', 28);
  addPageTitle(s, '课后作业 · 一个文档 + 一个数据任务', '双任务，对应本期两把武器');
  const top = L.CONTENT_TOP;
  const tasks = [
    ['任务 A', '文档', '选一个近期要写的真实文档（周报 / 方案 / 邮件 / 通知）', '用四要素法写 prompt → 生成初稿 → 迭代精修到可发出', C.PRIMARY],
    ['任务 B', '数据', '找一组散乱的真实数据（手边的 Excel / PDF / 聊天记录）', '让 Hermes 整理成结构化表格', C.CYAN],
  ];
  const colW = (CW - 0.5) / 2, ch = 2.4;
  tasks.forEach((t, i) => {
    const x = L.MARGIN + i * (colW + 0.5);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: t[4], fill: C.WHITE });
    addTag(s, { x: x + 0.3, y: top + 0.25, text: t[0], color: C.WHITE, bg: t[4], w: 1.1, h: 0.4 });
    s.addText(t[1], { x: x + 1.5, y: top + 0.25, w: colW - 1.7, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: t[4], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[2], { x: x + 0.3, y: top + 0.8, w: colW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
    s.addText(t[3], { x: x + 0.3, y: top + 1.55, w: colW - 0.6, h: 0.8, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
  });
  const by = top + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: by, w: CW, h: 0.85, accent: C.PURPLE, fill: 'F2F0FF', line: 'D6CFFB' });
  s.addText([
    { text: '加分项：', options: { bold: true, color: C.PURPLE } },
    { text: '把任务 A 和任务 B 串起来——用整理好的数据，生成一份带数据的文档（呼应页 22）。做到串联的同学，第 3 期会学得特别快。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: by, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
  const ay = by + 1.05;
  s.addText([
    { text: '提交方式：', options: { bold: true, color: C.TEXT_TITLE } },
    { text: '企业微信 / 课程社群    ', options: { color: C.TEXT_BODY } },
    { text: '截止时间：', options: { bold: true, color: C.TEXT_TITLE } },
    { text: '下节课前 24h', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN, y: ay, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// P29 Q&A
(function () {
  const s = page('收尾区 · 答疑 · 3 min', 29);
  addPageTitle(s, 'Q&A · 你的问题，现场答', '没人提问时用预设问题破冰');
  const top = L.CONTENT_TOP;
  s.addText('Q&A', { x: L.MARGIN, y: top, w: 3, h: 1.0, fontFace: F.TITLE, fontSize: 56, bold: true, color: C.PRIMARY_SOFT, align: 'left', valign: 'middle', margin: 0 });
  const qs = [
    ['生成的文档有 AI 味怎么办？', '给范文当参考、明确语气要求、提供个人惯用表达样本'],
    ['数据量很大它处理得了吗？', '分批处理 + 抽样核对，必要时分多轮喂；关键数字回原文复核'],
    ['每次都要重写 prompt 太麻烦？', '正好引出第 3 期 Skill —— 把反复用的 prompt 存成一键调用'],
  ];
  const qy = top + 1.2, qh = 1.0, gap = 0.2;
  qs.forEach((q, i) => {
    const y = qy + i * (qh + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: qh, accent: C.PRIMARY, fill: C.WHITE });
    s.addText([
      { text: 'Q  ', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H3 } },
      { text: q[0], options: { bold: true, color: C.TEXT_TITLE, fontSize: SZ.BODY } },
    ], { x: L.MARGIN + 0.3, y: y + 0.12, w: CW - 0.6, h: 0.45, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });
    s.addText([
      { text: 'A  ', options: { bold: true, color: C.GREEN } },
      { text: q[1], options: { color: C.TEXT_MUTED } },
    ], { x: L.MARGIN + 0.3, y: y + 0.55, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  });
})();

// P30 下节预告 + 本期小结
(function () {
  const s = page('收尾区 · 预告 + 小结 · 2 min', 30);
  addPageTitle(s, '下节课 · 第 3 期 · 通过 Chat 定义你的 Skill', '当你发现某个 prompt 反复在用——把它存成 Skill，下次一句话一键调用');
  const top = L.CONTENT_TOP;
  // 三个 takeaway
  s.addText('本期 3 个 takeaway（齐念一遍）', { x: L.MARGIN, y: top, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const tk = [
    ['认知', '文档生产 = 你的领域知识 + Hermes 的文字能力', '你是主编，四要素是框架', C.PRIMARY],
    ['能力', '数据处理 = 从乱到治', '关键数值必须人核', C.CYAN],
    ['组合', '两把武器串起来', '半自动化的工作流雏形', C.GREEN],
  ];
  const ch = 1.15, gap = 0.18;
  tk.forEach((t, i) => {
    const y = top + 0.5 + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: t[3], fill: C.WHITE });
    addNumberCircle(s, { x: L.MARGIN + 0.3, y: y + 0.3, d: 0.55, fill: t[3], text: i + 1 });
    s.addText(t[0], { x: L.MARGIN + 1.05, y: y + 0.18, w: 1.3, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: t[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[1], { x: L.MARGIN + 1.05, y: y + 0.55, w: 6.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[2], { x: L.MARGIN + 7.7, y: y + 0.18, w: CW - 7.9, h: ch - 0.36, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const py = top + 0.5 + 3 * (ch + gap) + 0.15;
  addCard(s, { x: L.MARGIN, y: py, w: CW, h: 0.7, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([
    { text: '下节预告：', options: { bold: true, color: C.PURPLE } },
    { text: '"当你发现某个 prompt 反复在用——把它存成 Skill，下次一句话一键调用。"', options: { italic: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: py, w: CW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P31 课程结束页
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('谢谢', { x: 0, y: 1.4, w: L.W, h: 0.8, fontFace: F.TITLE, fontSize: 44, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('下周三 19:00 见', { x: 0, y: 2.25, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  // 4 句收束语
  const tags = ['模板复用', '迭代优化', '数据核对', '组合拳'];
  const tw = 2.2, gap = 0.35, totalW = tw * 4 + gap * 3, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 3.3, w: tw, h: 0.65, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: '5B8DEF', width: 1 } });
    s.addText(t, { x, y: 3.3, w: tw, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('第 1 期你会用了，第 2 期你用熟了，第 3 期你来定义。', { x: 0, y: 4.4, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('扫码进入课程社群 · 提交作业、互相交流', { x: 0, y: 5.4, w: L.W, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

const out = process.argv[2] || 'session-02.pptx';
pres.writeFile({ fileName: out }).then(() => console.log('✓ 已生成 31 页:', out));
