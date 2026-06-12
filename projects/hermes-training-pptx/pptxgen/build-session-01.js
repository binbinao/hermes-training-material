/**
 * build-session-01.js — 第 1 期完整 31 页（腾讯蓝 · 浅底）
 *
 * 内容取自 outline.md（session-01）。样式 = style.js，组件 = components.js。
 * 用法（推荐）：cd projects/hermes-training-pptx && npm install && npm run build:session-01
 * 或直接：cd projects/hermes-training-pptx && node pptxgen/build-session-01.js output/session-01.pptx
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
pres.title = '认识 Hermes Agent & 日常信息处理 · 第 1 期';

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
// 三列色卡（痛点/方案/效果 等通用）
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
// 段 1 · 封面 + 课程地图
// ============================================================

// P01 封面
(function () {
  const s = darkPage();
  s.addShape('rect', { x: 0, y: 0, w: L.W, h: 3.0, fill: { color: C.BG_DARK_2 }, line: { type: 'none' } });
  orbs(s);
  addTag(s, { x: L.MARGIN, y: 1.2, text: '第 1 期 · 共 4 期', color: C.WHITE, bg: C.PRIMARY, w: 2.3, h: 0.4 });
  s.addText([
    { text: '认识 ', options: { color: C.TEXT_ON_DARK } },
    { text: 'Hermes Agent', options: { color: '5B8DEF' } },
  ], { x: L.MARGIN, y: 2.05, w: 11, h: 1.0, fontFace: F.TITLE, fontSize: SZ.COVER_TITLE, bold: true, align: 'left', valign: 'middle', margin: 0 });
  s.addText('从一次性问答 → 到可复用的 AI 工作流', { x: L.MARGIN, y: 3.05, w: 11, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
  const pts = [
    ['90 分钟 · 4 个现场 Demo', '边讲边演，看真实效果'],
    ['全程不写一行代码', '中文说人话就行'],
    ['课后带走 3 招', '可复用的信息处理工作流'],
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

// P02 课程地图定位
(function () {
  const s = page('封面 + 课程地图 · 1 min', 2);
  addPageTitle(s, '4 期路径 · 你现在在第 1 期', '本期是入门——难度最低，但后面所有内容的地基');
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP, w: CW, current: 0 });
  const defs = [
    ['第 1 期 · 认识 & 信息处理', '用得上（今天）', C.PRIMARY],
    ['第 2 期 · 文档生产 & 数据流程', '用得好', C.CYAN],
    ['第 3 期 · 通过 Chat 定义 Skill', '能复用', C.PURPLE],
    ['第 4 期 · 综合实战 & 毕业作品', '会沉淀', C.GREEN],
  ];
  const by = 4.55, bw = (CW - 0.9) / 4;
  defs.forEach((d, i) => {
    const x = L.MARGIN + i * (bw + 0.3);
    addCard(s, { x, y: by, w: bw, h: 1.5, fill: i === 0 ? C.PRIMARY_LITE : C.BG_GRAY, line: i === 0 ? C.PRIMARY : C.PRIMARY_SOFT });
    s.addText(d[0], { x: x + 0.18, y: by + 0.2, w: bw - 0.36, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'top', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(d[1], { x: x + 0.18, y: by + 0.95, w: bw - 0.36, h: 0.4, fontFace: F.BODY, fontSize: SZ.H3, bold: true, color: d[2], align: 'left', valign: 'middle', margin: 0 });
  });
  s.addText('本期学完的标志：能独立用 Hermes 完成"摘要 / 纪要 / 知识库问答"任意一招。', { x: L.MARGIN, y: by + 1.65, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 2 · 引子
// ============================================================

// P03 为什么开这门课（8h 拆分）
(function () {
  const s = page('引子 · 为什么开这门课 · 2 min', 3);
  addPageTitle(s, '每天 8 小时，多少花在"复制粘贴"上？', '一个普通知识工作者的一天');
  const rows = [
    ['整理资料 / 写周报 / 做会议纪要', '2.0h', C.RED, 2.0],
    ['改文档 / 抠表格 / 回邮件', '2.0h', C.AMBER, 2.0],
    ['开会 / 对齐 / 找人找文件', '1.6h', C.CYAN, 1.6],
    ['真正用于思考和创造', '2.4h', C.GREEN, 2.4],
  ];
  const top = L.CONTENT_TOP, barX = L.MARGIN + 4.6, barMaxW = 6.0, rh = 0.78;
  rows.forEach((r, i) => {
    const y = top + i * rh;
    s.addText(r[0], { x: L.MARGIN, y, w: 4.4, h: 0.55, fontFace: F.BODY, fontSize: SZ.BODY, color: i === 3 ? C.GREEN : C.TEXT_BODY, bold: i === 3, align: 'left', valign: 'middle', margin: 0 });
    s.addShape('roundRect', { x: barX, y: y + 0.08, w: barMaxW, h: 0.4, rectRadius: 0.04, fill: { color: C.BG_GRAY }, line: { type: 'none' } });
    s.addShape('roundRect', { x: barX, y: y + 0.08, w: barMaxW * (r[3] / 2.4), h: 0.4, rectRadius: 0.04, fill: { color: r[2] }, line: { type: 'none' } });
    s.addText(r[1], { x: barX + barMaxW + 0.15, y: y + 0.02, w: 0.9, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: r[2], align: 'left', valign: 'middle', margin: 0 });
  });
  const ty = top + 4 * rh + 0.2;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.95, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '约 70% 的时间花在"搬运信息"上。', options: { bold: true, color: C.TEXT_TITLE, breakLine: true } },
    { text: '我们不是缺时间，是把时间花在了机器更擅长的事情上。', options: { color: C.TEXT_BODY, italic: true } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.95, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P04 学员画像 & 带走什么
(function () {
  const s = page('引子 · 1 min', 4);
  addPageTitle(s, '4 期之后，你能带走什么？', '这不是一门工具科普课，是一门"把活干完"的产出课');
  const gifts = [
    ['①', '3-5 个可复用 Skill', '把今天的"一次性操作"沉淀成"一键调用"', C.PRIMARY],
    ['②', '一份个人 AI 使用方案', '知道哪些活交给 AI、哪些必须自己来', C.CYAN],
    ['③', '一群同行社群', '遇到问题有人答，看别人怎么用受启发', C.PURPLE],
  ];
  const top = L.CONTENT_TOP, colW = (CW - 0.6) / 3, ch = 2.7;
  gifts.forEach((g, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addCard(s, { x, y: top, w: colW, h: ch, fill: C.BG_GRAY, line: C.PRIMARY_SOFT, shadow: true });
    addNumberCircle(s, { x: x + colW / 2 - 0.35, y: top + 0.35, d: 0.7, fill: g[3], text: g[0], size: SZ.H2 });
    s.addText(g[1], { x: x + 0.25, y: top + 1.25, w: colW - 0.5, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'center', valign: 'middle', margin: 0 });
    s.addText(g[2], { x: x + 0.3, y: top + 1.85, w: colW - 0.6, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'center', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + ch + 0.3;
  s.addText('适合谁：每天和文档 / 数据 / 会议打交道的人——PM、售前、运营、HR、行政、研发都适用，不需要任何技术背景。', { x: L.MARGIN, y: ty, w: CW, h: 0.6, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P05 4 期路径总览
(function () {
  const s = page('引子 · 1 min', 5);
  addPageTitle(s, '4 期路径：从认识工具到沉淀 Skill', '每期都建立在上一期之上');
  const steps = [
    ['认识', '第 1 期', '听懂 Hermes 是什么、敢用、会用基础三招', C.PRIMARY],
    ['文档生产', '第 2 期', '从零写出专业文档、让数据自动成表', C.CYAN],
    ['定义 Skill', '第 3 期', '把反复用的 prompt 存成专属 Skill', C.PURPLE],
    ['实战', '第 4 期', '串联成完整工作流，产出毕业作品', C.GREEN],
  ];
  const top = L.CONTENT_TOP + 0.2, colW = (CW - 1.2) / 4, ch = 2.6;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.4);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: st[3], fill: C.WHITE });
    s.addText(st[1], { x: x + 0.25, y: top + 0.25, w: colW - 0.5, h: 0.35, fontFace: F.MONO, fontSize: SZ.SMALL, bold: true, color: st[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[0], { x: x + 0.25, y: top + 0.65, w: colW - 0.5, h: 0.55, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[2], { x: x + 0.25, y: top + 1.3, w: colW - 0.5, h: 1.1, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
    if (i < 3) addArrow(s, { x: x + colW + 0.05, y: top + ch / 2, color: st[3], size: 26 });
  });
  s.addText('入门（1）→ 进阶（2）→ 沉淀（3-4）。别缺课。', { x: L.MARGIN, y: top + ch + 0.4, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 3 · 概念区
// ============================================================

// P06 Hermes 是什么
(function () {
  const s = page('概念区 · 听懂 Hermes · 2 min', 6);
  addPageTitle(s, 'Hermes 不是又一个聊天机器人', '把它当成一个新来的、很聪明的实习生，而不是一个搜索框');
  const cards = [
    ['是什么', '一个懂你、能连你工作系统的 AI 助理', '不只是聊天，还能办事', C.PRIMARY],
    ['怎么用', '中文自然语言', '像给同事交代任务一样说清楚就行', C.CYAN],
    ['能给你', '可沉淀、可复用的工作能力', '不只是一次回答', C.PURPLE],
  ];
  const top = L.CONTENT_TOP, colW = (CW - 0.6) / 3, ch = 2.2;
  cards.forEach((c, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: c[3], fill: C.WHITE });
    addTag(s, { x: x + 0.25, y: top + 0.25, text: c[0], color: C.WHITE, bg: c[3], w: 1.1 });
    s.addText(c[1], { x: x + 0.3, y: top + 0.8, w: colW - 0.6, h: 0.8, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(c[2], { x: x + 0.3, y: top + 1.55, w: colW - 0.6, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  const ty = top + ch + 0.3;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.45, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText('对比锚点', { x: L.MARGIN + 0.3, y: ty + 0.15, w: 3, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  addList(s, { x: L.MARGIN + 0.35, y: ty + 0.5, w: CW - 0.7, h: 0.9, mark: 'dot', items: [
    '不是百度——搜索引擎，给你一堆链接自己挑',
    '不是公网 ChatGPT——聊得好，但碰不到你的工作系统和内部数据',
    '是腾讯内部、能连企微 / 文档 / 知识库、数据合规的那一个',
  ], size: SZ.SMALL, spaceAfter: 3 });
})();

// P07 5 个核心概念（上）
(function () {
  const s = page('概念区 · 2 min', 7);
  addPageTitle(s, '5 个核心概念 · 上半部分', 'Agent · Chat · Skill —— 各一句话 + 一个类比');
  const items = [
    ['Agent', '智能体', '能理解任务、自己拆步骤、调用工具去完成的"数字员工"', '不是计算器，是会办事的助理', C.PRIMARY],
    ['Chat', '对话', '你和 Hermes 沟通的方式，自然语言一来一回', '和同事发消息布置工作', C.CYAN],
    ['Skill', '技能', '把一套固定的做法打包，下次一键调用', '实习生学会的"标准动作"，不用每次重教', C.PURPLE],
  ];
  const top = L.CONTENT_TOP, ch = 1.25, gap = 0.25;
  items.forEach((it, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: it[4], fill: C.WHITE });
    s.addText(it[0], { x: L.MARGIN + 0.3, y: y + 0.18, w: 2.6, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: it[4], align: 'left', valign: 'middle', margin: 0 });
    s.addText(it[1], { x: L.MARGIN + 0.3, y: y + 0.72, w: 2.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
    s.addText(it[2], { x: L.MARGIN + 3.1, y: y + 0.18, w: 5.6, h: 0.9, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
    s.addText([{ text: '类比：', options: { bold: true, color: it[4] } }, { text: it[3], options: { color: C.TEXT_MUTED } }],
      { x: L.MARGIN + 8.9, y: y + 0.18, w: CW - 9.2, h: 0.9, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.05;
  s.addText('记忆口诀：Agent 是"谁"在干，Chat 是"怎么"交代，Skill 是"沉淀"下来的本事。', { x: L.MARGIN, y: ty, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
})();

// P08 5 个核心概念（下）+ 速记表
(function () {
  const s = page('概念区 · 2 min', 8);
  addPageTitle(s, '5 个核心概念 · 下半部分', '上下文记忆 · 校验机制 —— 用好它的关键');
  // 两张概念卡
  const top = L.CONTENT_TOP, cw2 = (CW - 0.4) / 2, ch = 1.5;
  const c2 = [
    ['上下文记忆', '一次对话里它记得你前面说过的话，不用每句重复背景', '注意：跨对话不一定记得，重要信息要重新交代', C.CYAN],
    ['校验机制', '它会给依据、可追溯来源，但不保证 100% 准确', '关键内容要你复核——初稿需签字', C.AMBER],
  ];
  c2.forEach((c, i) => {
    const x = L.MARGIN + i * (cw2 + 0.4);
    addAccentCard(s, { x, y: top, w: cw2, h: ch, accent: c[3], fill: C.WHITE });
    s.addText(c[0], { x: x + 0.3, y: top + 0.2, w: cw2 - 0.6, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(c[1], { x: x + 0.3, y: top + 0.62, w: cw2 - 0.6, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
    s.addText(c[2], { x: x + 0.3, y: top + 1.08, w: cw2 - 0.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.TINY, italic: true, color: c[3], align: 'left', valign: 'top', margin: 0 });
  });
  // 速记表
  const rows = [
    ['概念', '一句话', '类比'],
    ['Agent', '会办事的数字员工', '能干活的实习生'],
    ['Chat', '自然语言交代任务', '发消息布置工作'],
    ['Skill', '打包的标准动作', '学会的固定流程'],
    ['上下文记忆', '记得本次对话', '不失忆的同事'],
    ['校验机制', '给依据但要复核', '初稿需签字'],
  ];
  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) return { text: cell, options: { fill: { color: C.PRIMARY }, color: C.WHITE, bold: true, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } };
    const isKey = ci === 0;
    return { text: cell, options: { fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE }, color: isKey ? C.PRIMARY : C.TEXT_BODY, bold: isKey, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } };
  }));
  const ty = top + ch + 0.3;
  s.addTable(tableData, { x: L.MARGIN, y: ty, w: CW, colW: [2.8, 4.5, 4.63], rowH: 0.42, fontFace: F.BODY, border: { type: 'solid', color: C.PRIMARY_SOFT, pt: 0.5 }, margin: [2, 10, 2, 12] });
})();

// P09 Demo 1
(function () {
  const s = page('概念区 · Demo · 3 min', 9);
  addPageTitle(s, 'Demo 1 · 你的"乱糟糟"丢进来试试', '现场演示 · 一段大白话 → 结构化 todo 清单');
  const colW = (CW - 0.5) / 2, top = L.CONTENT_TOP, bodyH = 4.0;
  addAccentCard(s, { x: L.MARGIN, y: top, w: colW, h: bodyH, accent: C.PRIMARY, fill: C.WHITE });
  addTag(s, { x: L.MARGIN + 0.25, y: top + 0.22, text: '你随口说的', color: C.PRIMARY, bg: C.PRIMARY_LITE, w: 1.7 });
  s.addText('"下周要办个 20 人的部门团建，预算 1 万，要订场地、安排交通、定餐、买点小礼品，周五前给领导一个方案。"',
    { x: L.MARGIN + 0.3, y: top + 0.78, w: colW - 0.6, h: bodyH - 1.1, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, italic: true, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });
  addArrow(s, { x: L.MARGIN + colW, y: top + bodyH / 2, size: 32 });
  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: top, w: colW, h: bodyH, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: top + 0.22, text: 'Hermes 给的', color: C.GREEN, bg: 'DCF4EA', w: 1.9 });
  addList(s, { x: rx + 0.35, y: top + 0.85, w: colW - 0.7, h: bodyH - 1.1, mark: 'tick', items: [
    '场地预订 — 行政小李 · 周三前', '交通安排 — 行政小李 · 周三前', '餐饮预订 — 你本人 · 周四前', '礼品采购 — 助理小张 · 周四前', '方案撰写汇总 — 你本人 · 周五前',
  ], spaceAfter: 9 });
  const ty = top + bodyH + 0.25;
  s.addText([{ text: '看点：', options: { bold: true, color: C.PRIMARY } }, { text: '输入越随意，它越能帮你理清楚——一段话自动拆成有结构、有分工、有截止的可执行清单。互动：邀请 1 位学员现场提供真实需求。', options: { color: C.TEXT_MUTED } }],
    { x: L.MARGIN, y: ty, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
})();

// P10 能用 vs 必须复核 决策表
(function () {
  const s = page('概念区 · 2 min', 10);
  addPageTitle(s, '什么时候放心用 · 什么时候必须复核', '本期最实用的一页，建议截图收藏');
  const rows = [
    ['✅ 放心用（低风险、省时间）', '⚠️ 必须复核（高风险、要把关）'],
    ['资料整理、归纳、改写', '关键数字、金额、百分比'],
    ['初稿、草稿、提纲', '人名、职务、单位名称'],
    ['格式转换、翻译润色', '日期、截止时间、节点'],
    ['头脑风暴、起标题', '对外承诺、合同条款'],
    ['长文摘要、要点提炼', '法律 / 财务 / 合规结论'],
  ];
  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) return { text: cell, options: { fill: { color: ci === 0 ? C.GREEN : C.RED }, color: C.WHITE, bold: true, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
    return { text: cell, options: { fill: { color: ci === 0 ? 'F1FBF7' : 'FDEEEF' }, color: C.TEXT_BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
  }));
  s.addTable(tableData, { x: L.MARGIN, y: L.CONTENT_TOP, w: CW, colW: [CW / 2, CW / 2], rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62], fontFace: F.BODY, border: { type: 'solid', color: 'FFFFFF', pt: 2 }, margin: [3, 12, 3, 14] });
  const ty = L.CONTENT_TOP + 0.5 + 0.62 * 5 + 0.25;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([{ text: '判断口诀：', options: { bold: true, color: C.TEXT_TITLE } }, { text: '"对内、初稿、低风险" → 放心用；"对外、定稿、要负责" → 必须复核。', options: { color: C.TEXT_BODY } }],
    { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P11-13 三条边界（统一布局函数）
function boundarySlide(num, idx, title, sub, lines, oneLine) {
  const s = page('概念区 · 1.5 min', num);
  addPageTitle(s, title, sub);
  const top = L.CONTENT_TOP;
  // 左侧大号边界标号
  addCard(s, { x: L.MARGIN, y: top, w: 2.6, h: 3.4, fill: 'FDEEEF', line: 'F5CDD0' });
  s.addText('边界', { x: L.MARGIN, y: top + 0.6, w: 2.6, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, color: C.RED, align: 'center', valign: 'middle', margin: 0 });
  s.addText(String(idx), { x: L.MARGIN, y: top + 1.0, w: 2.6, h: 1.6, fontFace: F.TITLE, fontSize: 96, bold: true, color: C.RED, align: 'center', valign: 'middle', margin: 0 });
  // 右侧内容
  const rx = L.MARGIN + 2.9, rw = CW - 2.9;
  addAccentCard(s, { x: rx, y: top, w: rw, h: 3.4, accent: C.RED, fill: C.WHITE });
  addList(s, { x: rx + 0.35, y: top + 0.4, w: rw - 0.7, h: 2.3, mark: 'dot', markColor: C.RED, items: lines, size: SZ.BODY, spaceAfter: 10, lineMul: 1.3 });
  s.addText([{ text: '一句话：', options: { bold: true, color: C.RED } }, { text: oneLine, options: { bold: true, color: C.TEXT_TITLE } }],
    { x: rx + 0.35, y: top + 2.75, w: rw - 0.7, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, align: 'left', valign: 'middle', margin: 0 });
}
boundarySlide(11, 1, '边界 1 · 它不替你做判断', 'Hermes 给选项，你做决定', [
  'Hermes 给的是"初稿和选项"，拍板的永远是你',
  '越重要的决定，越要人来审——它能列 A/B/C 利弊，但选哪个、要不要发出去，是你的责任',
  '反例：把它生成的方案不看就转发给领导 → 出问题是你的锅',
], '它负责"给选项"，你负责"做决定"。');
boundarySlide(12, 2, '边界 2 · 它会偶尔"一本正经地胡说"', 'AI 有"幻觉"，你要会怀疑', [
  'AI 会用很笃定的语气说出错误的数字、不存在的引用',
  '关键数字、人名、日期、引用来源，必须回原文核对',
  '实操建议：让它"标注每条信息的出处"，方便快速核验',
  '典型翻车：财报数字、政策条款、技术参数——一旦错代价很大',
], '它很自信，但你要会怀疑。');
boundarySlide(13, 3, '边界 3 · 它不碰敏感数据', '合规是底线，不是建议', [
  '不要直接喂：客户名单、薪酬数据、未公开战略、合同金额、个人隐私',
  '处理敏感内容前先脱敏（真实姓名 / 金额替换成代号），处理完再还原',
  '遵守公司数据红线和信息安全规范——这是会被审计的',
], '方便很重要，但合规是不能踩的红线。');

// P14 一句话总结
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('一句话', { x: 0, y: 1.7, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  s.addText('能用、敢用，但不甩锅给它', { x: 0, y: 2.3, w: L.W, h: 1.0, fontFace: F.TITLE, fontSize: 44, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  const tags = [['不替你判断', C.RED], ['不保证准确', C.AMBER], ['不碰敏感数据', C.CYAN]];
  const tw = 2.6, gap = 0.4, totalW = tw * 3 + gap * 2, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 3.8, w: tw, h: 0.7, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: t[1], width: 1.5 } });
    s.addText(t[0], { x, y: 3.8, w: tw, h: 0.7, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: t[1], align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('理解了它的脾气，接下来我们就动手——看它到底能帮你干哪三件事。', { x: 0, y: 5.1, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: '概念区收束', page: 14, total: TOTAL, onDark: true });
})();

// ============================================================
// 段 4 · 实操区（3 招 + 4 Demo）
// ============================================================

// 招式讲解页（15/17/19）
function moveSlide(num, no, title, scenarios, prompt, tip) {
  const s = page('实操区 · 日常信息处理 · 2 min', num);
  addPageTitle(s, title, `信息处理第${no}式`);
  const top = L.CONTENT_TOP;
  // 适用场景
  addCard(s, { x: L.MARGIN, y: top, w: CW, h: 0.95, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([{ text: '适用场景：', options: { bold: true, color: C.PRIMARY } }, { text: scenarios, options: { color: C.TEXT_BODY } }],
    { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 0.95, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  // Prompt 模式
  const py = top + 1.2;
  addAccentCard(s, { x: L.MARGIN, y: py, w: CW, h: 1.8, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  s.addText('Prompt 模式', { x: L.MARGIN + 0.3, y: py + 0.18, w: 3, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.CYAN, align: 'left', valign: 'middle', margin: 0 });
  s.addText(prompt, { x: L.MARGIN + 0.3, y: py + 0.55, w: CW - 0.6, h: 1.1, fontFace: F.MONO, fontSize: SZ.BODY, color: C.TEXT_TITLE, align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
  // 关键技巧
  const ky = py + 2.0;
  s.addText([{ text: '关键技巧：', options: { bold: true, color: C.PRIMARY } }, { text: tip, options: { color: C.TEXT_BODY } }],
    { x: L.MARGIN, y: ky, w: CW, h: 0.6, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
}
moveSlide(15, '一', '信息处理第一式 · 长文档摘要', 'PRD / 方案 / 合同 / 技术档案 / 长报告，没时间逐字读',
  '"把这份文档提炼成 1 页要点，按【背景 / 核心需求 / 关键功能 / 风险 / 待确认事项】五部分输出，每部分不超过 3 条，标注页码出处。"',
  '给它"输出结构"，它就不会给你流水账；要"标注出处"，方便回查。');

// Demo 演示页（16/18/20）
function demoSlide2(num, title, sub, inputLabel, inputText, outLabel, outItems, watch, section) {
  const s = page(section, num);
  addPageTitle(s, title, sub);
  const colW = (CW - 0.5) / 2, top = L.CONTENT_TOP, bodyH = 4.0;
  addAccentCard(s, { x: L.MARGIN, y: top, w: colW, h: bodyH, accent: C.PRIMARY, fill: C.WHITE });
  addTag(s, { x: L.MARGIN + 0.25, y: top + 0.22, text: inputLabel, color: C.PRIMARY, bg: C.PRIMARY_LITE, w: 1.9 });
  s.addText(inputText, { x: L.MARGIN + 0.3, y: top + 0.78, w: colW - 0.6, h: bodyH - 1.1, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });
  addArrow(s, { x: L.MARGIN + colW, y: top + bodyH / 2, size: 32 });
  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: top, w: colW, h: bodyH, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: top + 0.22, text: outLabel, color: C.GREEN, bg: 'DCF4EA', w: 2.1 });
  addList(s, { x: rx + 0.35, y: top + 0.85, w: colW - 0.7, h: bodyH - 1.1, mark: 'tick', items: outItems, spaceAfter: 8 });
  const ty = top + bodyH + 0.25;
  s.addText([{ text: '看点：', options: { bold: true, color: C.PRIMARY } }, { text: watch, options: { color: C.TEXT_MUTED } }],
    { x: L.MARGIN, y: ty, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
}
demoSlide2(16, 'Demo 2 · 30 页 PRD 提炼成 1 页', '现场演示 · 上传真实 30 页 PRD（PDF）',
  '上传的 PDF', '一份真实的 30 页产品需求文档（PRD），加上"第一式"的摘要 prompt。',
  '10 秒出 1 页', ['背景', '核心需求', '关键功能清单', '主要风险', '验收标准'],
  '30 页的东西 10 秒出 1 页；再追问"第 3 个功能的技术依赖是什么"，它能定位到原文回答。摘要不是终点。', '实操区 · Demo · 5 min');
moveSlide(17, '二', '信息处理第二式 · 会议纪要', '周会 / 客户会 / 评审会，开完会没人愿意整理纪要',
  '"根据这段会议录音 / 文字记录，输出三部分——【关键决策】【待办事项（含负责人和截止时间）】【遗留问题】，待办用表格。"',
  '让它分"决策 / 待办 / 遗留"三类，而不是流水账式复述。');
demoSlide2(18, 'Demo 3 · 录音直接出决策清单', '现场演示 · 扔一段约 10 分钟的会议录音',
  '录音文件', '一段约 10 分钟的会议录音（或转写文字），加上"第二式"的纪要 prompt。',
  '10 秒出可发群纪要', ['关键决策 · 3 条', '待办表格（事项 / 负责人 / 截止）', '遗留问题 · 2 条'],
  '从"听一遍录音 30 分钟"到"10 秒出可发群的纪要"——会一散，纪要就出来了，再也不用周五补纪要。', '实操区 · Demo · 5 min');
moveSlide(19, '三', '信息处理第三式 · 知识库问答', '团队 wiki / 产品手册 / 法规库 / 维修手册——内容多、翻起来慢',
  '"基于这个知识库，回答：【你的问题】。请给出答案并标注引用的原文章节。"',
  '关键是"标注引用"——让答案可追溯，不是凭空生成。');
demoSlide2(20, 'Demo 4 · 知识库直接问', '现场演示 · 挂上一个团队 wiki / 手册链接',
  'wiki 链接 + 问题', '挂上团队 wiki 链接，问一个自然语言问题：\n"报销流程里，超过 5000 元需要谁审批？"',
  '秒级回答 + 出处', ['直接给出答案', '附原文引用章节', '可继续追问'],
  '从"在 wiki 里搜半天还找不到"到"直接问、秒回、带出处"。这一招放大到企业级，就是接下来的真实案例。', '实操区 · Demo · 5 min');

// ============================================================
// 段 5 · 案例区
// ============================================================

// 案例页通用（痛点/方案/效果 三栏 + 大数字条）
function caseSlide(num, title, sub, blocks, statNum, statTitle, statSub) {
  const s = page('案例区 · 真实场景 · 4 min', num);
  addPageTitle(s, title, sub);
  const top = L.CONTENT_TOP, bodyH = 3.0;
  threeBlocks(s, top, blocks, bodyH);
  const ny = top + bodyH + 0.35;
  s.addShape('roundRect', { x: L.MARGIN, y: ny, w: CW, h: 1.1, rectRadius: 0.1, fill: { color: C.BG_DARK }, line: { type: 'none' } });
  s.addText(statNum, { x: L.MARGIN + 0.4, y: ny, w: 2.6, h: 1.1, fontFace: F.TITLE, fontSize: SZ.STAT, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  s.addText([{ text: statTitle, options: { bold: true, color: C.TEXT_ON_DARK, fontSize: SZ.H2, breakLine: true } }, { text: statSub, options: { color: C.TEXT_ON_DARK_MUTED, fontSize: SZ.SMALL } }],
    { x: L.MARGIN + 3.2, y: ny, w: CW - 3.6, h: 1.1, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });
}
caseSlide(21, '案例 · 某车企「助理 Skill」', '行业实战 · 重复的多步骤操作，最适合打包成 Skill', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['领导群里一句"下午 3 点开会"', '要手动建会议、拉人、写文档、', '发邮件、建待办', '——一套下来 15-20 分钟'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['企微群里对 Hermes 说一句话', '自动串联四个系统：', '建会议 + 建文档', '+ 发邮件 + 建待办'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['20 分钟 → 15 秒', '效率约 80 倍', '一次配置，长期复用'] },
], '80×', '效率提升 80 倍', '从"我来做这一连串操作"到"我说一句、它替我做完"');
caseSlide(22, '案例 · 某车企售后手册原子化', '行业实战 · 这正是"第三式·知识库问答"的企业级放大版', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['故障检索要翻数百页 PDF', '平均 1 小时以上', '还要交叉比对多个文档'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['维修手册导入知识库', '自然语言提问：', '"故障代码 P1A00 的维修步骤"', '秒级返回 + 原文引用'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['1 小时 → 5 分钟', '准确率近 100%', '人人可查，不靠老师傅'] },
], '12×', '检索提速 12 倍', '刚才你看到的知识库 Demo，就是这家车企在用的');
caseSlide(23, '案例 · 我的一天 · 架构师', '内部实战 · 这是"第一式·摘要"的多文档对比升级版', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['客户发来 5 份技术架构 PDF', '共 80 页', '需提炼成技术档案摘要给售前'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['一次扔 5 份 PDF', '"提炼各产品核心能力、', '技术架构、适用场景，', '并对照输出成一张表"'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['半天 → 10 分钟', '多文档自动对照', '输出可直接给售前'] },
], '半天→10min', '多文档对照', '单文档摘要的进阶——一次喂多份、自动对齐成表');
caseSlide(24, '案例 · 我的一天 · PM', '内部实战 · 信息聚合 + 视角加工，从"读完"到"读出门道"', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['积压 30 份友商发布会公告', '/ 新闻稿', '需汇总成竞品动态周报'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['扔 30 份链接 / 文档', '"按日期整理各家发布重点，', '标注与我方产品的', '差异和威胁点"'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['2 天 → 30 分钟', '覆盖面更广', '带视角，不只是摘要'] },
], '2天→30min', '从读完到读出门道', 'AI 帮你做信息聚合 + 视角加工');

// P25 案例总结
(function () {
  const s = page('案例区收束 · 4 min', 25);
  addPageTitle(s, '4 个案例的共同点', '看清规律，下一期就能把它们变成"一键 Skill"');
  const top = L.CONTENT_TOP;
  // 三步流程
  const steps = [['扔材料', 'PDF / 录音 / 链接 / 表格'], ['一句话指令', '说清要什么结构'], ['自动出活', '可执行、可发出的成果']];
  const colW = (CW - 1.2) / 3, ch = 1.6;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.6);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: C.PRIMARY, fill: C.WHITE });
    s.addText(st[0], { x: x + 0.25, y: top + 0.3, w: colW - 0.5, h: 0.55, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[1], { x: x + 0.25, y: top + 0.9, w: colW - 0.5, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
    if (i < 2) addArrow(s, { x: x + colW + 0.1, y: top + ch / 2, size: 28 });
  });
  const ty = top + ch + 0.45;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.6, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  addList(s, { x: L.MARGIN + 0.35, y: ty + 0.25, w: CW - 0.7, h: 1.2, mark: 'dot', items: [
    '关键都在于"把任务结构化"——你说得越清楚要什么结构，它给得越好',
    '这 4 个案例今天还是"手动操作"，到第 3 期，它们都能变成"一键 Skill"',
  ], size: SZ.BODY, spaceAfter: 8 });
})();

// ============================================================
// 段 6 · 收尾区
// ============================================================

// P26 课后作业
(function () {
  const s = page('收尾区 · 作业 · 2 min', 26);
  addPageTitle(s, '课后作业 · 用 Hermes 处理本周一份真实资料', '"学会"和"用过一次"之间差着一道坎——这个作业帮你迈过去');
  const top = L.CONTENT_TOP;
  const steps = [['选材', 'PDF / 会议录音 / wiki 链接，任选其一', C.PRIMARY], ['处理', '套用今天三招之一（摘要 / 纪要 / 知识库问答）', C.CYAN], ['保存', '把输入和输出截图保存，下节课交流', C.GREEN]];
  const colW = (CW - 1.2) / 3, ch = 1.9;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.6);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: st[2], fill: C.WHITE });
    addNumberCircle(s, { x: x + 0.25, y: top + 0.25, d: 0.55, fill: st[2], text: i + 1 });
    s.addText(st[0], { x: x + 0.95, y: top + 0.25, w: colW - 1.2, h: 0.55, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[1], { x: x + 0.25, y: top + 0.95, w: colW - 0.5, h: 0.85, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
    if (i < 2) addArrow(s, { x: x + colW + 0.1, y: top + ch / 2, size: 26 });
  });
  const ty = top + ch + 0.4;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.0, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '提交方式：', options: { bold: true, color: C.TEXT_TITLE } }, { text: '企业微信 / 课程社群    ', options: { color: C.TEXT_BODY } },
    { text: '截止时间：', options: { bold: true, color: C.TEXT_TITLE } }, { text: '下节课前 24h', options: { color: C.TEXT_BODY, breakLine: true } },
    { text: '哪怕只做一招也行，关键是真的动手一次。', options: { italic: true, color: C.TEXT_MUTED } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 1.0, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.4, margin: 0 });
})();

// P27 Q&A
(function () {
  const s = page('收尾区 · 答疑 · 5 min', 27);
  addPageTitle(s, 'Q&A · 你的问题，现场答', '没人提问时用预设问题破冰');
  const top = L.CONTENT_TOP;
  s.addText('Q&A', { x: L.MARGIN, y: top, w: 3, h: 1.0, fontFace: F.TITLE, fontSize: 56, bold: true, color: C.PRIMARY_SOFT, align: 'left', valign: 'middle', margin: 0 });
  const qs = [
    ['它会不会把我的资料泄露出去？', '数据合规说明：内部部署、遵守数据红线，敏感内容先脱敏'],
    ['回答错了怎么办？', '复核机制：关键数字 / 人名回原文核对，让它标注出处'],
    ['我不会写 prompt 怎么办？', '说人话就行，下节课系统教四要素框架'],
  ];
  const qy = top + 1.2, qh = 1.0, gap = 0.2;
  qs.forEach((q, i) => {
    const y = qy + i * (qh + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: qh, accent: C.PRIMARY, fill: C.WHITE });
    s.addText([{ text: 'Q  ', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H3 } }, { text: q[0], options: { bold: true, color: C.TEXT_TITLE, fontSize: SZ.BODY } }],
      { x: L.MARGIN + 0.3, y: y + 0.12, w: CW - 0.6, h: 0.45, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });
    s.addText([{ text: 'A  ', options: { bold: true, color: C.GREEN } }, { text: q[1], options: { color: C.TEXT_MUTED } }],
      { x: L.MARGIN + 0.3, y: y + 0.55, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  });
})();

// P28 下节预告
(function () {
  const s = page('收尾区 · 预告 · 1 min', 28);
  addPageTitle(s, '下节课 · 第 2 期 · 文档生产 & 数据流程', '从"省时间"升级到"省脑子"');
  const top = L.CONTENT_TOP;
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 1.6, accent: C.CYAN, fill: 'F0FBFB', line: 'C5ECEA' });
  s.addText('"这期学会了\'读\'，下期学\'写\'——从零写出专业文档，让散乱数据自动成表。"',
    { x: L.MARGIN + 0.4, y: top, w: CW - 0.8, h: 1.6, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
  const ty = top + 1.9;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.4, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([{ text: '课后准备：', options: { bold: true, color: C.PRIMARY } }, { text: '带一份你最近要写的真实文档需求（周报 / 方案 / 邮件均可），下节课现场动手。', options: { color: C.TEXT_BODY } }],
    { x: L.MARGIN + 0.35, y: ty, w: CW - 0.7, h: 1.4, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P29 课程地图（已完成）
(function () {
  const s = page('收尾区 · 0.5 min', 29);
  addPageTitle(s, '你在第 1 期 · 已完成', '1/4 完成，地基已打好');
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP + 0.3, w: CW, done: 0, current: null });
  const ty = L.CONTENT_TOP + 0.3 + 2.4;
  s.addShape('roundRect', { x: L.MARGIN + CW / 2 - 2, y: ty, w: 4, h: 0.7, rectRadius: 0.1, fill: { color: C.GREEN }, line: { type: 'none' } });
  s.addText('✓  第 1 期 已完成', { x: L.MARGIN + CW / 2 - 2, y: ty, w: 4, h: 0.7, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.WHITE, align: 'center', valign: 'middle', margin: 0 });
})();

// P30 本期小结
(function () {
  const s = page('收尾区 · 小结 · 1.5 min', 30);
  addPageTitle(s, '三个 takeaway', '本期的"考点"——带学员齐念一遍');
  const top = L.CONTENT_TOP;
  const tk = [
    ['认知', 'Hermes 是新来的实习生', '聪明、肯干、需要你交代清楚、最后你把关', C.PRIMARY],
    ['能力', '掌握三招', '长文摘要 / 会议纪要 / 知识库问答', C.CYAN],
    ['边界', '能用、敢用，但不甩锅', '不替你判断 / 不保证准确 / 不碰敏感数据', C.RED],
  ];
  const ch = 1.4, gap = 0.25;
  tk.forEach((t, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: t[3], fill: C.WHITE });
    addNumberCircle(s, { x: L.MARGIN + 0.3, y: y + 0.42, d: 0.55, fill: t[3], text: i + 1 });
    s.addText(t[0], { x: L.MARGIN + 1.05, y: y + 0.2, w: 1.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: t[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[1], { x: L.MARGIN + 1.05, y: y + 0.58, w: 4.5, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[2], { x: L.MARGIN + 5.8, y: y + 0.2, w: CW - 6.1, h: 1.0, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  });
})();

// P31 封底
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('谢谢', { x: 0, y: 1.5, w: L.W, h: 0.8, fontFace: F.TITLE, fontSize: 44, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('下周三 19:00 见', { x: 0, y: 2.35, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  const tags = ['AI 生成', '人来判断', '结果可追溯', '风险需复核'];
  const tw = 2.2, gap = 0.35, totalW = tw * 4 + gap * 3, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 3.4, w: tw, h: 0.65, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: '5B8DEF', width: 1 } });
    s.addText(t, { x, y: 3.4, w: tw, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('工具不会替代你，但用工具的人，会替代不用的人。', { x: 0, y: 4.5, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('扫码进入课程社群 · 提交作业、互相交流', { x: 0, y: 5.5, w: L.W, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

const out = process.argv[2] || 'session-01.pptx';
pres.writeFile({ fileName: out }).then(() => console.log('✓ 已生成 31 页:', out));
