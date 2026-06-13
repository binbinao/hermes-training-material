/**
 * build-session-04.js — 第 4 期完整 35 页（腾讯蓝 · 浅底）
 *
 * 内容取自 outline.md（session-04 · 综合实战 & 毕业作品）。样式 = style.js，组件 = components.js。
 * 用法：cd projects/hermes-training-pptx && node pptxgen/build-session-04.js output/session-04.pptx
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
pres.title = '综合实战 & 毕业作品 · 第 4 期';

const TOTAL = 35;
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

// 背景装饰圆（封面/封底）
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

// Demo 进度指示条（横向 4 步，current = 当前高亮索引 0-3）
function addDemoPipeline(s, y, current) {
  const steps = ['Skill 1\n抓数据', 'Skill 2\n异动归因', 'Skill 3\n周报生成', 'Skill 4\n自检校验'];
  const segW = CW / 4;
  steps.forEach((label, i) => {
    const x = L.MARGIN + i * segW;
    const isCur = i === current;
    const isDone = i < current;
    const fill = isCur ? C.PRIMARY : isDone ? C.GREEN : C.BG_GRAY;
    const textColor = (isCur || isDone) ? C.WHITE : C.TEXT_MUTED;
    s.addShape('roundRect', { x: x + 0.1, y, w: segW - 0.2, h: 0.5, rectRadius: 0.06, fill: { color: fill }, line: { type: 'none' } });
    s.addText(label, { x: x + 0.1, y, w: segW - 0.2, h: 0.5, fontFace: F.BODY, fontSize: SZ.TINY, bold: isCur, color: textColor, align: 'center', valign: 'middle', margin: 0, lineSpacingMultiple: 1.1 });
    if (i < 3) {
      addArrow(s, { x: x + segW - 0.2, y: y + 0.25, color: isDone ? C.GREEN : C.PRIMARY_SOFT, size: 18 });
    }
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
  addTag(s, { x: L.MARGIN, y: 1.2, text: '第 4 期 · 共 4 期 · 综合实战 & 毕业作品', color: C.WHITE, bg: C.GREEN, w: 4.2, h: 0.4 });
  s.addText([
    { text: '综合实战', options: { color: '5B8DEF' } },
    { text: ' & ', options: { color: C.TEXT_ON_DARK } },
    { text: '毕业作品', options: { color: 'F5A623' } },
  ], { x: L.MARGIN, y: 2.05, w: 11, h: 1.0, fontFace: F.TITLE, fontSize: SZ.COVER_TITLE, bold: true, align: 'left', valign: 'middle', margin: 0 });
  s.addText('把 3 期能力，串成你自己的工作流', { x: L.MARGIN, y: 3.05, w: 11, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
  const pts = [
    ['不再加新工具', '把已有能力组合成生产线'],
    ['1 个综合 Demo + 3 条毕业路径', '任选其一'],
    ['提交作品 → 评审通关 → 毕业凭证', '课后两周内'],
  ];
  const cw = 3.62, gap = 0.32, cy = 4.25, ch = 1.3;
  pts.forEach((p, i) => {
    const x = L.MARGIN + i * (cw + gap);
    s.addShape('roundRect', { x, y: cy, w: cw, h: ch, rectRadius: 0.08, fill: { color: C.BG_DARK_2 }, line: { color: '2B3E70', width: 1 } });
    s.addShape('rect', { x: x + 0.25, y: cy + 0.3, w: 0.06, h: 0.7, fill: { color: C.GREEN }, line: { type: 'none' } });
    s.addText(p[0], { x: x + 0.45, y: cy + 0.22, w: cw - 0.65, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_ON_DARK, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: x + 0.45, y: cy + 0.72, w: cw - 0.65, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  s.addText('讲师 / 助教 / 评审委员 🚧 待确认', { x: L.MARGIN, y: 6.3, w: 11, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// P02 4 期路径地图（1-3 已完成，4 = 当前）
(function () {
  const s = page('封面 + 课程地图 · 3 min', 2);
  addPageTitle(s, '你现在在第 4 期 · 已走过的 3 期', '前 3 期是把每件武器拿熟，这期是组合拳 + 实战考核');
  // 时间线：sessions 1-3 done, session 4 current
  // addTimeline 支持 done=单值，这里我们手动标注多个 done
  // 用 current=3 + 自定义完成感：通过 addTimeline current=3, done=0 仅标最后一个"done"
  // 改为手绘 4 期阶梯，保留逻辑清晰
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP - 0.05, w: CW, current: 3 });
  const defs = [
    ['第 1 期 · 信息处理', '用得上：摘要 / 纪要 / 知识库问答', C.PRIMARY, true],
    ['第 2 期 · 文档生产 & 数据流程', '用得好：四要素 prompt + 数据清洗', C.CYAN, true],
    ['第 3 期 · Chat 定义 Skill', '能复用：把反复用的 prompt 沉淀成一键技能', C.PURPLE, true],
    ['第 4 期 · 综合实战 & 毕业作品', '会沉淀：组合 + 出活 + 出师', C.GREEN, false],
  ];
  const by = 4.55, bw = (CW - 0.9) / 4;
  defs.forEach((d, i) => {
    const x = L.MARGIN + i * (bw + 0.3);
    const isLast = i === 3;
    addCard(s, { x, y: by, w: bw, h: 1.5, fill: isLast ? 'E8F8F0' : C.BG_GRAY, line: isLast ? C.GREEN : (d[2] === C.PRIMARY ? C.PRIMARY_SOFT : C.PRIMARY_SOFT) });
    s.addText(d[0], { x: x + 0.18, y: by + 0.2, w: bw - 0.36, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'top', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(d[1], { x: x + 0.18, y: by + 0.9, w: bw - 0.36, h: 0.5, fontFace: F.BODY, fontSize: SZ.TINY, color: d[3] ? C.GREEN : C.GREEN, align: 'left', valign: 'middle', margin: 0 });
  });
  s.addText('前 3 期是把每件武器拿熟，这期是组合拳 + 实战考核。', { x: L.MARGIN, y: by + 1.65, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 2 · 引子（页 3-5）
// ============================================================

// P03 三周前 vs 今天的你
(function () {
  const s = page('引子 · 你已经走到哪了 · 6 min', 3);
  addPageTitle(s, '三周前 vs 今天的你', '先看到自己的进步，再聊为什么还需要这一期');
  const top = L.CONTENT_TOP;
  const colW = (CW - 0.5) / 2, ch = 2.8;
  // 左列：三周前
  addAccentCard(s, { x: L.MARGIN, y: top, w: colW, h: ch, accent: C.TEXT_MUTED, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  addTag(s, { x: L.MARGIN + 0.25, y: top + 0.22, text: '三周前', color: C.WHITE, bg: C.TEXT_MUTED, w: 1.2 });
  addList(s, { x: L.MARGIN + 0.35, y: top + 0.75, w: colW - 0.7, h: ch - 0.9, mark: 'dot', markColor: C.TEXT_MUTED, items: [
    '听说过 AI、用过两次 ChatGPT',
    '不知道 Hermes 是什么',
    '周报耗时：90 分钟',
    '长文摘要：1 小时',
    '重复任务：每次现写 prompt',
  ], size: SZ.SMALL, spaceAfter: 6 });
  // 右列：今天
  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: top, w: colW, h: ch, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: top + 0.22, text: '今天的你', color: C.WHITE, bg: C.GREEN, w: 1.3 });
  addList(s, { x: rx + 0.35, y: top + 0.75, w: colW - 0.7, h: ch - 0.9, mark: 'tick', items: [
    '会用三招处理信息',
    '能写四要素 prompt',
    '有 1-2 个自己的 Skill',
    '周报耗时：15 分钟',
    '长文摘要：5 分钟',
  ], size: SZ.SMALL, spaceAfter: 6 });
  const ty = top + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.8, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText('"你已经走到了多数同事还没起步的位置。"', { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.8, fontFace: F.BODY, fontSize: SZ.H3, italic: true, bold: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0 });
})();

// P04 但你可能踩过这些坑
(function () {
  const s = page('引子 · 2 min', 4);
  addPageTitle(s, '走到这里，你可能也踩过这些坑', '4 个新人最常见的"半成品"状态');
  const top = L.CONTENT_TOP;
  const pits = [
    ['坑 1 · 学了但没串起来', '三招会用，但每次还是一招招手动接，没形成流程', C.RED],
    ['坑 2 · Skill 散落各处', '每个会话各自定义 Skill，没沉淀、用完就忘', C.AMBER],
    ['坑 3 · 太信 AI 不复核', '数据/人名/金额直接复制粘贴，被领导抓出错', C.CYAN],
    ['坑 4 · 不敢真用在重要场景', '学了一身本事，关键时刻还是手工干', C.PURPLE],
  ];
  const colW = (CW - 0.4) / 2, ch = 1.45;
  pits.forEach((p, i) => {
    const r = Math.floor(i / 2), col = i % 2;
    const x = L.MARGIN + col * (colW + 0.4);
    const y = top + r * (ch + 0.28);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: p[2], fill: C.WHITE });
    s.addText(p[0], { x: x + 0.3, y: y + 0.2, w: colW - 0.6, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: p[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: x + 0.3, y: y + 0.68, w: colW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 2 * ch + 0.5;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.75, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText('"会用 ≠ 用得起来；用得起来 ≠ 用得放心。这一期就是补这两段。"', { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.75, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: C.TEXT_TITLE, align: 'center', valign: 'middle', margin: 0 });
})();

// P05 这一期的目标 · 出师 4 步
(function () {
  const s = page('引子 · 2.5 min', 5);
  addPageTitle(s, '这一期的目标 · 出师 4 步', '把今天 90 分钟的路线图抛出来');
  const top = L.CONTENT_TOP;
  const steps = [
    ['①', '串起来', '把 3 期能力组合成一条多 Skill 工作流（综合 Demo）', C.PRIMARY],
    ['②', '看清边界', '哪些任务该交、哪些必须自己干、哪些是红线', C.CYAN],
    ['③', '看真实', '看一家车企整组织怎么用、看小王怎么把流程分给同事', C.PURPLE],
    ['④', '交作业', '选一条路径、做毕业作品、通过评审、拿到毕业凭证', C.GREEN],
  ];
  const ch = 1.1, gap = 0.22;
  steps.forEach((st, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: st[3], fill: C.WHITE });
    s.addText(st[0], { x: L.MARGIN + 0.25, y, w: 0.55, h: ch, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: st[3], align: 'center', valign: 'middle', margin: 0 });
    s.addText(st[1], { x: L.MARGIN + 0.95, y: y + 0.18, w: 2.6, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(st[2], { x: L.MARGIN + 3.7, y: y + 0.18, w: CW - 3.9, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + 4 * (ch + gap) + 0.1;
  s.addText('出师标志：作品被评审通过 + 真实场景跑通一遍 + 同事接得住', { x: L.MARGIN, y: ty, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 3 · 用法闭环 + 边界（页 6-11）
// ============================================================

// P06 Hermes 用法闭环 · 4 步循环
(function () {
  const s = page('概念区 · 用法闭环 · 12 min', 6);
  addPageTitle(s, 'Hermes 用法闭环 · 4 步循环', '一次性使用是工具，循环使用才是能力');
  const top = L.CONTENT_TOP;
  // 4 步横向流程卡
  const steps = [
    ['① 提需求', '说清楚要什么、给谁看、什么格式（四要素 prompt）', C.PRIMARY],
    ['② 给材料', '喂事实，不让它瞎编（文档/数据/示例/反例）', C.CYAN],
    ['③ 校验产出', '关键数字/人名/结论必查，对照原文复核', C.AMBER],
    ['④ 沉淀为 Skill', '反复用的 prompt 存成 Skill，下次一键调用', C.GREEN],
  ];
  const colW = (CW - 0.9) / 4, ch = 2.6;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: st[2], fill: C.WHITE });
    s.addText(st[0], { x: x + 0.25, y: top + 0.25, w: colW - 0.5, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: st[2], align: 'left', valign: 'middle', lineSpacingMultiple: 1.1, margin: 0 });
    s.addText(st[1], { x: x + 0.25, y: top + 0.95, w: colW - 0.5, h: 1.45, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
    if (i < 3) addArrow(s, { x: x + colW, y: top + ch / 2, color: st[2], size: 24 });
  });
  // 闭环说明
  const ty = top + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.9, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  s.addText([
    { text: '闭环关键：', options: { bold: true, color: C.GREEN } },
    { text: '第 4 步把这次的"经验"留下，下次就直接从第 1 步跳到调用。', options: { color: C.TEXT_BODY, breakLine: true } },
    { text: '"一次性使用是工具，循环使用才是能力。"', options: { bold: true, italic: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.9, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.35, margin: 0 });
})();

// P07 适合 vs 不适合 Hermes 的任务
(function () {
  const s = page('概念区 · 用法闭环 · 2.5 min', 7);
  addPageTitle(s, '哪些活该交给它 · 哪些活必须你来', '口诀：重复/阅读/起草/清洗/校验 → 交；决策/创意/敏感/合规/人际 → 留');
  const rows = [
    ['✅ 适合交给 Hermes', '❌ 不适合交给 Hermes'],
    ['重复性操作（周报/月报/通知）', '涉密决策（薪酬/战略/重大投资）'],
    ['大量阅读（长文档/多源对比）', '创意主张（新概念/品牌定位）'],
    ['起草初稿（PPT/方案/邮件）', '客户敏感判断（关系/承诺/让步）'],
    ['数据清洗与格式转换', '法律 / 财务 / 合规 结论'],
    ['标准化的检查与校验', '跨人协调 / 谈判 / 共情'],
  ];
  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) return { text: cell, options: { fill: { color: ci === 0 ? C.GREEN : C.RED }, color: C.WHITE, bold: true, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
    return { text: cell, options: { fill: { color: ci === 0 ? 'F1FBF7' : 'FDEEEF' }, color: C.TEXT_BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
  }));
  s.addTable(tableData, { x: L.MARGIN, y: L.CONTENT_TOP, w: CW, colW: [CW / 2, CW / 2], rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62], fontFace: F.BODY, border: { type: 'solid', color: 'FFFFFF', pt: 2 }, margin: [3, 12, 3, 14] });
  const ty = L.CONTENT_TOP + 0.5 + 0.62 * 5 + 0.25;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '判断口诀：', options: { bold: true, color: C.PRIMARY } },
    { text: '"重复、阅读、起草、清洗、校验 → 交给它；决策、创意、敏感、合规、人际 → 留给自己。"', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P08 反例 · 不能丢给它的活
(function () {
  const s = page('概念区 · 边界 · 2 min', 8);
  addPageTitle(s, '一个反例 · 不能丢给它的活长什么样', '越是要承担后果的事，越要人来');
  const top = L.CONTENT_TOP;
  // 场景卡
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 0.8, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '场景：', options: { bold: true, color: C.AMBER } },
    { text: '某员工把"客户续约谈判要点 + 客户高管偏好 + 我方底价"喂给 AI，要求生成谈判策略', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 0.8, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  // 三层风险
  const ry = top + 1.0;
  s.addText('三层风险', { x: L.MARGIN, y: ry, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
  const risks = [
    ['数据敏感', '底价泄露风险'],
    ['决策外包', '谈判策略本质是判断'],
    ['责任真空', '出问题谁担？'],
  ];
  const colW = (CW - 0.6) / 3, ch = 1.0;
  risks.forEach((r, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: ry + 0.45, w: colW, h: ch, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
    s.addText(r[0], { x: x + 0.25, y: ry + 0.52, w: colW - 0.5, h: 0.38, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
    s.addText(r[1], { x: x + 0.25, y: ry + 0.9, w: colW - 0.5, h: 0.45, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', margin: 0 });
  });
  // 正确姿势
  const py = ry + 0.45 + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: py, w: CW, h: 1.0, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  s.addText([
    { text: '正确姿势：', options: { bold: true, color: C.GREEN } },
    { text: 'AI 可以帮你做"行业惯例梳理 / 历史合同对比 / 话术润色"——但底价、让步空间、最终拍板，必须你来。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: py, w: CW - 0.6, h: 0.6, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  s.addText('"越是要承担后果的事，越要人来。Hermes 是助理，不是决策者。"', { x: L.MARGIN + 0.3, y: py + 0.6, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
})();

// P09 边界 1 · 数据敏感与合规红线
(function () {
  const s = page('概念区 · 合规边界 · 2 min', 9);
  addPageTitle(s, '边界 1 · 数据敏感与合规红线', '合规不是 AI 的责任，是你的责任');
  const top = L.CONTENT_TOP;
  const lines = [
    ['不直接喂', '客户名单 / 薪酬 / 未公开战略 / 合同金额 / 个人隐私 / 内部财务'],
    ['必须脱敏', '处理前用代号替换真实姓名 / 金额 / 公司名，处理完再人工还原'],
    ['遵守内规', '公司数据分级和信息安全规范是底线，不是建议'],
    ['可追溯', '用 Hermes 处理涉敏内容前，问自己："这个对话被审计的话我能解释清楚吗"'],
  ];
  const ch = 0.95, gap = 0.2;
  lines.forEach((l, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: C.RED, fill: C.WHITE });
    addTag(s, { x: L.MARGIN + 0.3, y: y + 0.2, text: l[0], color: C.WHITE, bg: C.RED, w: 1.2 });
    s.addText(l[1], { x: L.MARGIN + 1.65, y: y + 0.1, w: CW - 1.9, h: ch - 0.2, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 4 * (ch + gap) + 0.1;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
  s.addText('"合规不是 AI 的责任，是你的责任。"', { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.H3, bold: true, italic: true, color: C.RED, align: 'center', valign: 'middle', margin: 0 });
})();

// P10 边界 2 · 决定权和责任始终在你手里
(function () {
  const s = page('概念区 · 决策边界 · 2 min', 10);
  addPageTitle(s, '边界 2 · 决定权和责任始终在你手里', 'AI 帮你出初稿，决定权和责任始终在你手里');
  const top = L.CONTENT_TOP;
  const pts = [
    ['AI 出初稿，你出决定', '任何对外文档/任何关键决策/任何要签字的内容，过一遍是你的工作', C.PRIMARY],
    ['越自动越要审', 'Skill 越好用，越容易"放手不看"，反而是事故高发区', C.AMBER],
    ['责任不会被外包', '出了问题，"AI 写的"不是免责理由', C.RED],
  ];
  const ch = 1.05, gap = 0.25;
  pts.forEach((p, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: p[2], fill: C.WHITE });
    s.addText(p[0], { x: L.MARGIN + 0.3, y: y + 0.15, w: 5.5, h: 0.4, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: L.MARGIN + 0.3, y: y + 0.6, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.1;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '中心句：', options: { bold: true, color: C.PRIMARY } },
    { text: '"AI 帮你出初稿，决定权和责任始终在你手里。"', options: { bold: true, color: C.TEXT_TITLE, fontSize: SZ.H3 } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.BODY, align: 'center', valign: 'middle', margin: 0 });
})();

// P11 4 字心法 · 用/校/沉/守
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('一句话收束 · 4 字心法', { x: 0, y: 1.3, w: L.W, h: 0.45, fontFace: F.BODY, fontSize: SZ.H3, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  // 4 大字
  const chars = [
    ['用', '提需求 + 给材料\n让它干合适的活', C.PRIMARY],
    ['校', '关键数据/结论/人名必复核', C.AMBER],
    ['沉', '反复用的 prompt 存成 Skill\n把经验留下', C.GREEN],
    ['守', '守住合规和决策权两条红线', C.RED],
  ];
  const tw = 2.6, gap = 0.4, totalW = tw * 4 + gap * 3, sx = (L.W - totalW) / 2;
  chars.forEach((c, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 2.1, w: tw, h: 3.2, rectRadius: 0.12, fill: { color: C.BG_DARK_2 }, line: { color: c[2], width: 1.5 } });
    s.addText(c[0], { x, y: 2.2, w: tw, h: 1.2, fontFace: F.TITLE, fontSize: 56, bold: true, color: c[2], align: 'center', valign: 'middle', margin: 0 });
    s.addText(c[1], { x: x + 0.2, y: 3.45, w: tw - 0.4, h: 1.7, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
  });
  s.addText('心法说完，下面我们用一个完整的工作流，把"用 / 校 / 沉 / 守"四件事一次跑给你看。', { x: 0, y: 5.8, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: '概念区收束 · 4 字心法', page: 11, total: TOTAL, onDark: true });
})();
