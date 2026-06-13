/**
 * build-session-03.js — 第 3 期完整 33 页（腾讯蓝 · 浅底）
 *
 * 内容取自 outline.md（session-03 · 通过 Chat 定义你的 Skill）。样式 = style.js，组件 = components.js。
 * 用法（推荐）：cd projects/hermes-training-pptx && npm install && npm run build:session-03
 * 或直接：cd projects/hermes-training-pptx && node pptxgen/build-session-03.js output/session-03.pptx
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
pres.title = '通过 Chat 定义你的 Skill · 第 3 期';

const TOTAL = 33;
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
// 段 1 · 封面 + 课程地图（页 1-2 · 3 min）
// ============================================================

// P01 封面
(function () {
  const s = darkPage();
  s.addShape('rect', { x: 0, y: 0, w: L.W, h: 3.0, fill: { color: C.BG_DARK_2 }, line: { type: 'none' } });
  orbs(s);
  addTag(s, { x: L.MARGIN, y: 1.2, text: '第 3 期 · 共 4 期', color: C.WHITE, bg: C.PRIMARY, w: 2.3, h: 0.4 });
  s.addText([
    { text: '通过 ', options: { color: C.TEXT_ON_DARK } },
    { text: 'Chat 定义', options: { color: '5B8DEF' } },
    { text: ' 你的 ', options: { color: C.TEXT_ON_DARK } },
    { text: 'Skill', options: { color: '5B8DEF' } },
  ], { x: L.MARGIN, y: 2.05, w: 11, h: 1.0, fontFace: F.TITLE, fontSize: SZ.COVER_TITLE, bold: true, align: 'left', valign: 'middle', margin: 0 });
  s.addText('从"用得熟"到"能复用 · 能交付"', { x: L.MARGIN, y: 3.05, w: 11, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
  const pts = [
    ['90 分钟 · 1 个完整 Demo（一气呵成 6 步）', '从定义到调用到迭代全流程跟下来'],
    ['全程不写代码，用 Chat 把你的"操作经验"喂给 Hermes', '说人话就行'],
    ['课后带走一个属于你自己的 Skill + 一份模板', '可填空 · 立刻上手'],
  ];
  const cw = 3.62, gap = 0.32, cy = 4.25, ch = 1.3;
  pts.forEach((p, i) => {
    const x = L.MARGIN + i * (cw + gap);
    s.addShape('roundRect', { x, y: cy, w: cw, h: ch, rectRadius: 0.08, fill: { color: C.BG_DARK_2 }, line: { color: '2B3E70', width: 1 } });
    s.addShape('rect', { x: x + 0.25, y: cy + 0.3, w: 0.06, h: 0.7, fill: { color: '5B8DEF' }, line: { type: 'none' } });
    s.addText(p[0], { x: x + 0.45, y: cy + 0.22, w: cw - 0.65, h: 0.5, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: C.TEXT_ON_DARK, align: 'left', valign: 'middle', margin: 0 });
    s.addText(p[1], { x: x + 0.45, y: cy + 0.72, w: cw - 0.65, h: 0.4, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  s.addText('每周三 19:00 – 20:30   ·   共 4 期   ·   讲师 + 助教全程答疑', { x: L.MARGIN, y: 6.3, w: 11, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// P02 课程地图定位 + 上期回顾
(function () {
  const s = page('封面 + 课程地图 · 3 min', 2);
  addPageTitle(s, '你现在在第 3 期 · 前两期你带走了什么', '前两期你能用、用得熟；这期你来定义——把熟练的东西打包给别人也能用');
  // 上半：4 期路径
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP - 0.05, w: CW, current: 2, done: 1 });
  // 下半：S1+S2 复习
  const ry = 4.4;
  s.addText('前两期能力小结', { x: L.MARGIN, y: ry, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const moves = [
    ['S1', '三招处理', '长文摘要 / 会议纪要 / 知识库问答', C.PRIMARY],
    ['S2', '两把武器', '四要素 prompt 写文档 / 数据流程整理', C.CYAN],
    ['伏笔', '已埋钩子', '周报模板、参数对比矩阵 = Skill 雏形', C.PURPLE],
  ];
  const colW = (CW - 0.6) / 3, ch = 1.2;
  moves.forEach((m, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: ry + 0.45, w: colW, h: ch, accent: m[3], fill: C.WHITE });
    s.addText(m[0], { x: x + 0.25, y: ry + 0.55, w: 0.7, h: ch - 0.2, fontFace: F.TITLE, fontSize: SZ.H2, bold: true, color: m[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(m[1], { x: x + 1.0, y: ry + 0.55, w: colW - 1.2, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(m[2], { x: x + 1.0, y: ry + 0.97, w: colW - 1.2, h: 0.55, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  s.addText('前两期你能用、用得熟；这期你来定义——把熟练的东西打包给别人也能用。', { x: L.MARGIN, y: ry + 1.75, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'center', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 2 · 引子 · 为什么要定义 Skill（页 3-5 · 7 min）
// ============================================================

// P03 重复信号
(function () {
  const s = page('引子 · 为什么要定义 Skill · 3 min', 3);
  addPageTitle(s, '你是不是已经写过 N 次同一段 prompt？', '三个高频"重复信号"——对号入座');
  const top = L.CONTENT_TOP;
  const signals = [
    ['信号 1 · 每周都在重写', '周报 / 月报 / 例会纪要——每次从头敲 prompt，效果还不稳定', C.AMBER],
    ['信号 2 · 改了又改', '同一类任务，今天写好的 prompt，下周想用却找不到，重新摸索', C.CYAN],
    ['信号 3 · 没法分享', '同事问"你那个 prompt 怎么写的？"，你只能粘一长串文本过去，对方还得自己再调', C.PURPLE],
  ];
  const ch = 1.4, gap = 0.2;
  signals.forEach((sg, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: sg[2], fill: C.WHITE });
    s.addText(sg[0], { x: L.MARGIN + 0.3, y: y + 0.2, w: 5.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: sg[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(sg[1], { x: L.MARGIN + 0.3, y: y + 0.7, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.1;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '3 次以上重复 = AI 在喊你：', options: { bold: true, color: C.TEXT_TITLE } },
    { text: '"把我打包了吧。"', options: { bold: true, italic: true, color: C.PRIMARY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P04 不打包的代价
(function () {
  const s = page('引子 · 不打包的代价 · 2 min', 4);
  addPageTitle(s, '不打包的三大代价', '从"个人省时间"思维，升到"团队和组织受益"思维');
  const top = L.CONTENT_TOP;
  const costs = [
    ['代价 1 · 质量飘忽', '每次重写 prompt，措辞略有差异，输出质量随手感波动', C.RED],
    ['代价 2 · 经验留不下', '你摸索半年的"好用模板"，离职带走 / 换岗丢失，团队从零再来', C.AMBER],
    ['代价 3 · 协作有壁垒', '同岗位的同事用不上你的方法，团队效率拉不平', C.CYAN],
  ];
  const ch = 1.35, gap = 0.22;
  costs.forEach((c, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: c[2], fill: C.WHITE });
    s.addText(c[0], { x: L.MARGIN + 0.3, y: y + 0.2, w: 5.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: c[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(c[1], { x: L.MARGIN + 0.3, y: y + 0.68, w: CW - 0.6, h: 0.6, fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.1;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
  s.addText([
    { text: '不打包 = ', options: { bold: true, color: C.TEXT_TITLE } },
    { text: '永远在重新发明轮子', options: { bold: true, color: C.RED } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.H3, align: 'center', valign: 'middle', margin: 0 });
})();

// P05 本期目标
(function () {
  const s = page('引子 · 本期目标 · 2 min', 5);
  addPageTitle(s, '90 分钟后，你要带走什么', '三个明确产出 + 本期不教什么');
  const top = L.CONTENT_TOP;
  const outputs = [
    ['①', '一个属于你的 Skill', '现场和大家一起定义"会议纪要 Skill"，结尾你要构思自己的第一个', C.PRIMARY],
    ['②', 'Skill 6 元素心法', '一个看完就能套用的定义框架', C.CYAN],
    ['③', '一份可填空的 Skill 模板', '带回家照着填，立刻能上手', C.GREEN],
  ];
  const colW = (CW - 0.6) / 3, ch = 2.5;
  outputs.forEach((o, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: o[3], fill: C.WHITE });
    addNumberCircle(s, { x: x + colW / 2 - 0.35, y: top + 0.3, d: 0.7, fill: o[3], text: o[0], size: SZ.H2 });
    s.addText(o[1], { x: x + 0.25, y: top + 1.15, w: colW - 0.5, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'center', valign: 'middle', lineSpacingMultiple: 1.15, margin: 0 });
    s.addText(o[2], { x: x + 0.3, y: top + 1.8, w: colW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'center', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + ch + 0.3;
  addCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.85, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([
    { text: '本期不教什么：', options: { bold: true, color: C.TEXT_TITLE } },
    { text: '不写代码、不碰系统提示词、不讲底层模型——全程在 Chat 里"说人话"完成定义', options: { color: C.TEXT_MUTED } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.85, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 3 · 概念区 · 听懂 Skill（页 6-11 · 15 min）
// ============================================================

// P06 Skill 是什么
(function () {
  const s = page('概念区 · 听懂 Skill · 2 min', 6);
  addPageTitle(s, 'Skill 不是新工具，是"打包好的工作经验"', '把它当成一个实习生学会的"标准动作"——不用每次重教');
  const top = L.CONTENT_TOP;
  // 是什么卡
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 1.3, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '是什么  ', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H3 } },
    { text: '把一段反复使用的 prompt + 输入要求 + 输出格式 + 校验规则，打包成一个有名字的"动作"，下次喊它名字就能用', options: { color: C.TEXT_TITLE, fontSize: SZ.BODY } },
  ], { x: L.MARGIN + 0.3, y: top, w: CW - 0.6, h: 1.3, fontFace: F.BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.35, margin: 0 });
  // 类比
  const ay = top + 1.5;
  addCard(s, { x: L.MARGIN, y: ay, w: CW, h: 0.9, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText([
    { text: '类比：', options: { bold: true, color: C.CYAN } },
    { text: '实习生第一年你天天教，第二年他自己有了"标准动作"——这个标准动作就是 Skill；你不用再重复教一遍', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ay, w: CW - 0.6, h: 0.9, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
  // 不是什么
  const ny = ay + 1.1;
  s.addText('不是什么', { x: L.MARGIN, y: ny, w: CW, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
  const nots = [
    ['不是"系统提示词"', '那是工程师的活，今天我们不碰'],
    ['不是新软件', '就在原来的 Chat 里完成，不用学新工具'],
    ['不是写死的脚本', 'Skill 自己会处理新输入，不是只能跑同一份数据'],
  ];
  const ncw = (CW - 0.6) / 3;
  nots.forEach((n, i) => {
    const x = L.MARGIN + i * (ncw + 0.3);
    addAccentCard(s, { x, y: ny + 0.4, w: ncw, h: 1.1, accent: C.RED, fill: 'FDEEEF', line: 'F5CDD0' });
    s.addText(n[0], { x: x + 0.25, y: ny + 0.5, w: ncw - 0.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: C.RED, align: 'left', valign: 'middle', margin: 0 });
    s.addText(n[1], { x: x + 0.25, y: ny + 0.95, w: ncw - 0.5, h: 0.5, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
})();

// P07 什么时候该打包
(function () {
  const s = page('概念区 · 2.5 min', 7);
  addPageTitle(s, '什么样的事情值得打包？', '三选一的判断标准（满足任一即可）+ 反例避坑');
  const top = L.CONTENT_TOP;
  const criteria = [
    ['标准 1 · 重复 3 次以上', '你或团队对同类任务用过 3 次以上类似 prompt', C.PRIMARY],
    ['标准 2 · 团队要对齐', '不同人做同一类活，输出质量差太大，需要"统一基线"', C.CYAN],
    ['标准 3 · 经验要传承', '资深员工的隐性经验（怎么审 8D 报告 / 怎么写好周报），希望新人也能用上', C.GREEN],
  ];
  const colW = (CW - 0.6) / 3, ch = 2.0;
  criteria.forEach((c, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: c[2], fill: C.WHITE });
    s.addText(c[0], { x: x + 0.25, y: top + 0.22, w: colW - 0.5, h: 0.55, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: c[2], align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
    s.addText(c[1], { x: x + 0.25, y: top + 0.88, w: colW - 0.5, h: 1.0, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.25, margin: 0 });
  });
  const ty = top + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.2, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([{ text: '反过来，先别急着打包：', options: { bold: true, color: C.AMBER } }],
    { x: L.MARGIN + 0.3, y: ty + 0.1, w: CW - 0.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  addList(s, { x: L.MARGIN + 0.35, y: ty + 0.5, w: CW - 0.7, h: 0.7, mark: 'cross', markColor: C.AMBER, items: [
    '偶尔做一次的特殊任务',
    '还在探索期没成型的工作',
    '内容每次都完全不一样',
  ], size: SZ.SMALL, spaceAfter: 3 });
})();

// P08 6 元素一览
(function () {
  const s = page('概念区 · 2 min', 8);
  addPageTitle(s, '好 Skill 的 6 个零件', '先全图建立印象——建议截图收藏');
  const rows = [
    ['元素', '一句话说明', '类比'],
    ['① 触发名', '这个 Skill 叫什么、用什么句式喊它', '给员工起名字'],
    ['② 输入要求', '用户得提供什么材料 / 字段', '让员工知道"先给我什么"'],
    ['③ 指令本体', '它要怎么处理这些材料', '员工的"标准动作"'],
    ['④ 输出格式', '结果长什么样、几栏几条', '员工"交差的样子"'],
    ['⑤ 示例', '一个好输入 + 好输出范例', '给员工看"参考答卷"'],
    ['⑥ 校验规则', '输出前要自检的几条红线', '员工自己先过一遍'],
  ];
  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) return { text: cell, options: { fill: { color: C.PRIMARY }, color: C.WHITE, bold: true, fontSize: SZ.BODY, align: 'left', valign: 'middle' } };
    const isKey = ci === 0;
    const colors = [C.PRIMARY, C.CYAN, C.PURPLE, C.GREEN, C.AMBER, C.RED];
    return { text: cell, options: { fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE }, color: isKey ? colors[ri - 1] : C.TEXT_BODY, bold: isKey, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } };
  }));
  s.addTable(tableData, { x: L.MARGIN, y: L.CONTENT_TOP, w: CW, colW: [2.4, 5.5, 4.03], rowH: [0.45, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55], fontFace: F.BODY, border: { type: 'solid', color: C.PRIMARY_SOFT, pt: 0.5 }, margin: [3, 10, 3, 12] });
  const ty = L.CONTENT_TOP + 0.45 + 0.55 * 6 + 0.25;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '提示：', options: { bold: true, color: C.AMBER } },
    { text: '六者缺一，Skill 都会"不稳"——不是输出飘，就是没人能复用', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P09 6 元素详解（上）
(function () {
  const s = page('概念区 · 3 min', 9);
  addPageTitle(s, '6 元素详解（上）· 输入 · 指令 · 输出', '这 3 个元素决定 Skill 能不能跑');
  const top = L.CONTENT_TOP;
  const elems = [
    {
      num: '②', name: '输入要求', color: C.CYAN,
      bad: '模糊："给我会议内容"',
      good: '清晰："会议录音文字稿（≥500 字）+ 与会人列表（可选）"',
    },
    {
      num: '③', name: '指令本体', color: C.PURPLE,
      bad: '一句话："整理纪要"',
      good: '分步："识别 → 决策 / 待办 / 遗留 → 各自归类 → 待办标负责人和截止 → 加一句风险提示"',
    },
    {
      num: '④', name: '输出格式', color: C.GREEN,
      bad: '"整理一下"',
      good: '"三段式：决策 3 条 ≤ 1 行 / 待办用表格三列（事项·负责人·截止）/ 遗留 2-3 条带提问"',
    },
  ];
  const ch = 1.45, gap = 0.2;
  elems.forEach((e, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: e.color, fill: C.WHITE });
    s.addText(e.num, { x: L.MARGIN + 0.25, y: y + 0.2, w: 0.55, h: ch - 0.4, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: e.color, align: 'left', valign: 'middle', margin: 0 });
    s.addText(e.name, { x: L.MARGIN + 0.85, y: y + 0.18, w: 2.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText([{ text: '❌ ', options: { color: C.RED } }, { text: e.bad, options: { color: C.TEXT_MUTED, italic: true } }],
      { x: L.MARGIN + 0.85, y: y + 0.62, w: CW - 1.1, h: 0.35, fontFace: F.MONO, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
    s.addText([{ text: '✅ ', options: { color: C.GREEN } }, { text: e.good, options: { color: C.TEXT_BODY } }],
      { x: L.MARGIN + 0.85, y: y + 0.97, w: CW - 1.1, h: 0.42, fontFace: F.MONO, fontSize: SZ.TINY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
})();

// P10 6 元素详解（下）
(function () {
  const s = page('概念区 · 3 min', 10);
  addPageTitle(s, '6 元素详解（下）· 示例 · 校验 · 触发', '这 3 个元素决定 Skill 稳不稳、好不好被叫起来');
  const top = L.CONTENT_TOP;
  const elems = [
    {
      num: '⑤', name: '示例', color: C.AMBER,
      body: '至少给一份"好输入 → 好输出"的样本，让 Skill 知道你心里的"参考答卷"',
      tip: '技巧：给一份"完美样本"+ 一份"反面教材（要避免的样子）"，效果更稳',
    },
    {
      num: '⑥', name: '校验规则', color: C.RED,
      body: 'Skill 输出前要自检的几条红线（关键数据是否齐 / 人名是否回原文 / 待办是否有截止 / 是否漏关键决策）',
      tip: '技巧：把校验写成清单，让 Hermes 自己一项项过——"如果有未填项，请标注\'待补充\'，不要瞎编"',
    },
    {
      num: '①', name: '触发名 + 触发句式', color: C.PRIMARY,
      body: '给 Skill 起名字（动词 + 对象，如"会议纪要 Skill"/"8D 审核 Skill"）+ 约定怎么"喊它"',
      tip: '触发句式：固定起手"用[Skill 名]处理：……"，让 Hermes 一秒识别',
    },
  ];
  const ch = 1.45, gap = 0.2;
  elems.forEach((e, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: e.color, fill: C.WHITE });
    s.addText(e.num, { x: L.MARGIN + 0.25, y: y + 0.2, w: 0.55, h: ch - 0.4, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: e.color, align: 'left', valign: 'middle', margin: 0 });
    s.addText(e.name, { x: L.MARGIN + 0.85, y: y + 0.18, w: 3.5, h: 0.45, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(e.body, { x: L.MARGIN + 0.85, y: y + 0.65, w: CW - 1.1, h: 0.42, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
    s.addText([{ text: '技巧：', options: { bold: true, color: e.color } }, { text: e.tip.replace(/^技巧：/, ''), options: { color: C.TEXT_MUTED, italic: true } }],
      { x: L.MARGIN + 0.85, y: y + 1.05, w: CW - 1.1, h: 0.36, fontFace: F.BODY, fontSize: SZ.TINY, align: 'left', valign: 'top', lineSpacingMultiple: 1.15, margin: 0 });
  });
})();

// P11 概念收束
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('一句话', { x: 0, y: 1.7, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  s.addText('把"做法"写下来，让 Hermes 替你执行', { x: 0, y: 2.3, w: L.W, h: 0.9, fontFace: F.TITLE, fontSize: 38, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('Skill = 你的做法 + Hermes 的执行力 + 团队的复用权', { x: 0, y: 3.25, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  const tags = [['是什么 · 打包好的 prompt', C.PRIMARY], ['为什么 · 重复/对齐/传承', C.CYAN], ['怎么写 · 6 元素缺一不可', C.PURPLE]];
  const tw = 3.4, gap = 0.4, totalW = tw * 3 + gap * 2, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 4.1, w: tw, h: 0.7, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: t[1], width: 1.5 } });
    s.addText(t[0], { x, y: 4.1, w: tw, h: 0.7, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: t[1], align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('理解了 6 元素，接下来动手——我们一起在 Chat 里，一步步把"会议纪要"变成一个真正的 Skill。', { x: 0, y: 5.2, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.BODY, italic: true, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: '概念区收束', page: 11, total: TOTAL, onDark: true });
})();

// ============================================================
// 段 4 · Demo 区 · 用 Chat 定义"会议纪要 Skill"全流程（页 12-19 · 26 min）
// ============================================================

// P12 Demo 预热
(function () {
  const s = page('Demo 区 · 动手前 · 2 min', 12);
  addPageTitle(s, '动手前 · 为什么选"会议纪要"这个场景', '选材逻辑 + Demo 路线图——让你心里有谱');
  const top = L.CONTENT_TOP;
  // 选材理由
  const reasons = [
    ['理由 1', '学员都熟（S1 已经做过一次）', '关注力都在"打包"上，不在"任务本身"', C.PRIMARY],
    ['理由 2', '输入输出标准（录音/文字 → 决策+待办+遗留）', '容易看出 Skill 好不好', C.CYAN],
    ['理由 3', '全员能用（每个部门都开会）', '课后立刻能用上', C.GREEN],
  ];
  const colW = (CW - 0.6) / 3, rh = 1.3;
  reasons.forEach((r, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: rh, accent: r[3], fill: C.WHITE });
    addTag(s, { x: x + 0.25, y: top + 0.22, text: r[0], color: C.WHITE, bg: r[3], w: 1.0 });
    s.addText(r[1], { x: x + 0.25, y: top + 0.63, w: colW - 0.5, h: 0.4, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(r[2], { x: x + 0.25, y: top + 1.0, w: colW - 0.5, h: 0.28, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_MUTED, align: 'left', valign: 'top', margin: 0 });
  });
  // Demo 路线图
  const ry = top + rh + 0.3;
  s.addText('Demo 路线图（提前预告）', { x: L.MARGIN, y: ry, w: CW, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const steps = ['步骤 1 · 描述需求给 Chat', '步骤 2 · Chat 反问，你补背景', '步骤 3 · 给输入示例 + 期望输出', '步骤 4 · 命名 + 触发词 + 保存', '步骤 5 · 调用 Skill 跑真实素材', '步骤 6 · 发现 bug，迭代修正'];
  const sw = (CW - 1.0) / 6;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (sw + 0.2);
    const color = [C.PRIMARY, C.CYAN, C.PURPLE, C.GREEN, C.AMBER, C.RED][i];
    addCard(s, { x, y: ry + 0.4, w: sw, h: 1.4, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
    addNumberCircle(s, { x: x + sw / 2 - 0.25, y: ry + 0.5, d: 0.5, fill: color, text: i + 1 });
    s.addText(st, { x: x + 0.1, y: ry + 1.1, w: sw - 0.2, h: 0.65, fontFace: F.BODY, fontSize: SZ.TINY, color: C.TEXT_BODY, align: 'center', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
    if (i < 5) addArrow(s, { x: x + sw, y: ry + 0.4 + 0.7, color, size: 18 });
  });
})();

// Demo 步骤页通用函数
function demoStepSlide(num, stepNo, stepColor, title, sub, inputLabel, inputText, noteLabel, noteText, watchText) {
  const s = page(`Demo 区 · 步骤 ${stepNo} · 4 min`, num);
  // 步骤序号徽章
  s.addShape('roundRect', { x: L.MARGIN, y: L.TITLE_Y - 0.05, w: 1.4, h: 0.65, rectRadius: 0.08, fill: { color: stepColor }, line: { type: 'none' } });
  s.addText(`步骤 ${stepNo}`, { x: L.MARGIN, y: L.TITLE_Y - 0.05, w: 1.4, h: 0.65, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: C.WHITE, align: 'center', valign: 'middle', margin: 0 });
  s.addText(title, { x: L.MARGIN + 1.6, y: L.TITLE_Y, w: L.W - 2 * L.MARGIN - 1.6, h: 0.6, fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
  s.addText(sub, { x: L.MARGIN + 1.6, y: L.SUB_Y, w: L.W - 2 * L.MARGIN - 1.6, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
  const top = L.CONTENT_TOP;
  const colW = (CW - 0.5) / 2, bodyH = 3.6;
  addAccentCard(s, { x: L.MARGIN, y: top, w: colW, h: bodyH, accent: stepColor, fill: C.WHITE });
  addTag(s, { x: L.MARGIN + 0.25, y: top + 0.22, text: inputLabel, color: stepColor, bg: C.PRIMARY_LITE, w: 2.0 });
  s.addText(inputText, { x: L.MARGIN + 0.3, y: top + 0.78, w: colW - 0.6, h: bodyH - 1.05, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, italic: true, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });
  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: top, w: colW, h: bodyH, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: top + 0.22, text: noteLabel, color: C.GREEN, bg: 'DCF4EA', w: 2.0 });
  s.addText(noteText, { x: rx + 0.3, y: top + 0.78, w: colW - 0.6, h: bodyH - 1.05, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.35, margin: 0 });
  const ty = top + bodyH + 0.2;
  s.addText([{ text: '看点：', options: { bold: true, color: C.PRIMARY } }, { text: watchText, options: { color: C.TEXT_MUTED } }],
    { x: L.MARGIN, y: ty, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: `Demo 区 · 步骤 ${stepNo}`, page: num, total: TOTAL });
  return s;
}

// P13 步骤 1
demoStepSlide(13, 1, C.PRIMARY,
  '把需求"说"给 Chat 听', '现场演示——打开 Chat，用大白话告诉 Hermes 你想要什么样的 Skill',
  '现场输入',
  '"我要做一个会议纪要 Skill，每次会后我把录音文字稿丢给它，它要帮我整理出\'本次决策 / 待办事项 / 遗留问题\'三块；待办要带负责人和截止时间；最后还要提示我有没有漏掉的风险点。"',
  '关键动作',
  '用"我要做一个 XX Skill ……"起手，把"想要的输入、想要的输出、想要的检查"一口气说出来。\n\nHermes 此时只是"听"——它会复述并问你几个问题（下一步）。\n\n主动比被动效率高：先把需求说完整，别等它问。',
  '主动描述完整需求，避免来回拉锯',
);

// P14 步骤 2
demoStepSlide(14, 2, C.CYAN,
  '让 Chat 反问，你补背景', '现场演示——Hermes 自动反问，每一个问题都在帮你把 6 元素想清楚',
  '典型反问场景',
  '"录音文字稿一般多长？是否需要先做摘要？"\n"待办事项的截止时间，如果会上没说，要怎么处理？"\n"决策和待办分不清楚的内容，归到哪一类？"\n"输出语言、风格是正式还是轻松？"',
  '现场示范回答',
  '录音文字稿通常 1000-5000 字。\n没说截止默认"本周内"。\n分不清的归到"遗留问题"。\n风格正式但不官腔。\n\n关键认知：Chat 反问 = 它在帮你做"6 元素自检"——省得你后面踩坑。',
  '反问环节别敷衍——每个回答都直接进 Skill 的内容',
);

// P15 步骤 3
demoStepSlide(15, 3, C.PURPLE,
  '喂一份"参考答卷"', '现场演示——粘贴真实会议片段 + 你心目中"完美整理后"的样子',
  '现场输入素材',
  '一段 300 字左右的会议文字稿（讨论 X 项目排期，含 2 个决策、3 个待办、1 个遗留）。\n\n配套期望输出：手写的一份"完美版"——决策 2 条 / 待办表格 3 行 / 遗留 1 条 + 风险提示一句。\n\n告诉 Chat："以这段对话为输入，以下面这份整理后的内容为期望输出，请你学习这种风格。"',
  '示例的力量',
  '给一个示例，比讲十句要求都管用——这是 Skill 稳定性的最大杠杆。\n\n你给它 1 个好样本，它能模仿出 100 次稳定输出。\n\n有条件时给一份"好样本"+ 一份"反面教材"，效果更稳。',
  '"示例"是 Skill 从 60 分到 80 分最快的路',
);

// P16 步骤 4
demoStepSlide(16, 4, C.GREEN,
  '给它起名字、装上"开关"', '现场演示——把刚才一通对话沉淀成一个有名字、能呼叫的 Skill',
  '命名 + 触发句式',
  '命名：\n"会议纪要整理 Skill"——动词 + 对象，避免"小助手"这种模糊名。\n\n触发句式：\n约定"今后只要我说\'用会议纪要 Skill 处理：[文字稿]\'，你就按上面那套规则做"。\n\n保存动作：\n让 Hermes 把刚才商定的 6 元素汇总成一段"Skill 描述"，你确认后保存到 Skill 库。',
  '诞生瞬间',
  'Skill 描述全文（约 200-400 字，6 元素齐全）：\n\n【触发名】会议纪要整理 Skill\n【输入】录音文字稿 ≥500 字\n【指令】识别 → 决策/待办/遗留归类 → 待办标负责人+截止 → 风险提示\n【输出】三段式：决策/待办表格/遗留\n【示例】（刚才那份）\n【校验】三块是否齐全，截止是否有填',
  '这是"从聊天 → Skill 实体"的关键瞬间——Skill 真的诞生了',
);

// P17 步骤 5
demoStepSlide(17, 5, C.AMBER,
  '一句话喊它出来干活', '现场演示——用全新的真实会议文字稿测试 Skill',
  '真实素材测试',
  '邀请一位学员现场提供一段近期真实会议文字稿（≥500 字）。\n\n触发：\n"用会议纪要 Skill 处理：[粘贴文字稿]"\n\n预期输出：\n决策 / 待办（带负责人 + 截止时间）/ 遗留 / 风险提示——结构完全和示例一致。',
  '对比差距',
  '同样的素材：\n\n❌ 不调用 Skill 的随手 prompt → 输出结构不稳、格式飘\n\n✅ 调用 Skill → 三块齐全、格式稳定、风险提示自动出现\n\n差距一眼看出来。',
  '邀请提供素材的学员上来念输出——学员第一次看到"我刚定义的 Skill 真的能用"',
);

// P18 步骤 6
demoStepSlide(18, 6, C.RED,
  '发现问题，回 Chat 修', '现场演示——刚跑出来的输出大概率有 1-2 处不完美，回到 Chat 修',
  '典型 bug 场景',
  '"待办没有截止时间"\n→ 修："如果原文没说，默认\'本周五\'并标注\'待确认\'"\n\n"风险提示太泛"\n→ 修："风险提示必须引用原文具体段落，不要泛泛说"\n\n"输出格式偶尔少一栏"\n→ 修："每次输出前自检 3 块是否齐全，缺则补\'无\'"',
  '迭代是常态',
  '关键动作：\n直接和 Chat 说"刚才输出的 XX 不对，下次起这样改：……"，Hermes 会更新 Skill 描述。\n\n关键认知：\nSkill 不是定义一次就完美，是用一次改一次，3-5 轮就能稳定——和带新员工一个道理。\n\n打破"Skill 必须一次写好"的迷思——迭代是常态，不是失败。',
  'Skill 不是定义一次就完美，用一次改一次才是正确姿势',
);

// P19 Demo 总结 · 6 步定义法
(function () {
  const s = page('Demo 区 · Demo 总结 · 2 min', 19);
  addPageTitle(s, '6 步定义法 · 课后照着抄', '把刚才 8 页压缩成一张可带走的卡片');
  const top = L.CONTENT_TOP;
  const steps = [
    ['第 1 步 · 描述需求', '一口气讲完输入、输出、检查', C.PRIMARY],
    ['第 2 步 · 反问补全', 'Chat 问什么答什么，别敷衍', C.CYAN],
    ['第 3 步 · 给示例', '一份好样本，胜过十句要求', C.PURPLE],
    ['第 4 步 · 命名 + 保存', '动词+对象起名，约定触发句式', C.GREEN],
    ['第 5 步 · 真实素材测试', '拿一份新材料试跑', C.AMBER],
    ['第 6 步 · 发现 bug → 回 Chat 修', '3-5 轮迭代到稳', C.RED],
  ];
  const colW = (CW - 0.9) / 3, ch = 1.35;
  steps.forEach((st, i) => {
    const r = Math.floor(i / 3), col = i % 3;
    const x = L.MARGIN + col * (colW + 0.45);
    const y = top + r * (ch + 0.25);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: st[2], fill: C.WHITE });
    s.addText(st[0], { x: x + 0.25, y: y + 0.22, w: colW - 0.5, h: 0.48, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: st[2], align: 'left', valign: 'middle', lineSpacingMultiple: 1.1, margin: 0 });
    s.addText(st[1], { x: x + 0.25, y: y + 0.75, w: colW - 0.5, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + 2 * (ch + 0.25) + 0.15;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.75, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '一句话：', options: { bold: true, color: C.PRIMARY } },
    { text: '定义 Skill 不是写文档，是和 Chat 来回聊几轮，把你脑子里的做法"聊"出来。今天教的 6 步法对所有 Skill 通用，不只是会议纪要。', options: { italic: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.75, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 5 · 案例区 + Skill 模板（页 20-26 · 21 min）
// ============================================================

// 案例页通用（痛点/方案/效果 三栏 + 大数字条）
function caseSlide(num, title, sub, blocks, statNum, statTitle, statSub) {
  const s = page('案例区 · 4 min', num);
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

// P20 行业实战 1：8D 质量审核 Skill
caseSlide(20, '案例 · 某车企「8D 质量审核 Skill」', '行业实战 · Skill 是"专家经验的容器"——资深员工不再是稀缺瓶颈', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['8D 报告审核由资深', '质量工程师负责', '每份 30-60 min', '资深人少、新人没经验'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['把资深工程师审核 checklist', '沉淀为 Skill', '输入 8D 报告（PDF/文字）', '→ D1-D8 完备性/缺失/建议/风险'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['每份审核 60min → 5min', '新人上手期 3 个月 → 2 周', '资深只过最后把关'] },
], '12×', '审核提速 12 倍', '专家经验变成团队可调用的 Skill——规模化的钥匙');

// P21 行业实战 2：售后投诉响应 Skill
caseSlide(21, '案例 · 某车企「售后投诉响应 Skill」', '行业实战 · Skill 让"个人能力"变成"团队基线"——不靠天赋靠流程', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['客服每天接 50+ 投诉', '回复语气不一', '漏关键字段（车架号/保修状态）', '有舆情风险'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['把"金牌客服"SOP 打包成 Skill', '输入投诉文本', '→ 投诉分级（A/B/C）', '+ 标准回复 + 必查字段 + 跟进 todo'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['回复合格率 70% → 95%', '平均响应 12min → 3min', '客户满意度提升一档'] },
], '95%', '回复合格率', 'S1 是"查得快"，本期是"答得好"——能力升维');

// P22 内部实战：小王周报 Skill
caseSlide(22, '案例 · 我的一天 · 小王（PM 助理）「周报生成 Skill」', '内部实战 · 重复 3 次以上 = Skill 化的最强信号；从个人省时间，外溢到全团队', [
  { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['每周五写周报', '从企微群/文档/todo 拼凑', '每次 30min 搭框架', '格式还不一致，被 Leader 提醒'] },
  { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['用 6 步法定义"周报 Skill"', '输入：本周关键词+上周遗留+下周草稿', '→ 五段式标准周报', '（完成/进行/风险/下周/需支持）'] },
  { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['30min → 5min', '格式统一', 'Leader 汇总周报省 80% 时间'] },
], '6×', '个人效率提升 6 倍', 'S2 页 11 周报 Demo 的升级——从一次性 prompt 到 Skill');

// P23 内部实战：研发团队 PR 评审 SOP Skill
(function () {
  const s = page('案例区 · 3 min', 23);
  addPageTitle(s, '案例 · 研发团队「PR 评审 SOP Skill」', '内部实战 · 团队 SOP → 可调用 Skill 是组织能力升级的杠杆点');
  const top = L.CONTENT_TOP, bodyH = 2.8;
  threeBlocks(s, top, [
    { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['PR 评审标准散落在各人脑子里', '新人评审深浅不一', '关键风险常被漏', '资深 reviewer 重复指出同类问题'] },
    { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['把 PR 评审 checklist 打包成 Skill', '6 维度：命名/边界/性能/安全/测试/文档', '输入 PR diff', '→ 6 维度逐项评审 + 高优问题列表'] },
    { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['评审基线统一', '新人产出对齐资深', '单 PR 评审 40min → 15min'] },
  ], bodyH);
  const ny = top + bodyH + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ny, w: CW, h: 1.0, accent: C.PURPLE, fill: 'F2F0FF', line: 'D6CFFB' });
  s.addText([
    { text: '对非研发学员的启示：', options: { bold: true, color: C.PURPLE } },
    { text: '"SOP 打包成 Skill"是通用模式——合同审核 checklist / 新人入职检查表 / 招聘评估表，都可以套用同样的方式', options: { color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ny, w: CW - 0.6, h: 1.0, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
})();

// P24 案例小结
(function () {
  const s = page('案例区收束 · 2 min', 24);
  addPageTitle(s, '4 个案例的共同模式', '共同模式 + 三层价值递进');
  const top = L.CONTENT_TOP;
  // 共同模式箭头
  const steps = [['某个人脑子里\n反复用的做法', C.PRIMARY], ['团队都能调用\n的 Skill', C.GREEN]];
  const sw = (CW - 2.0) / 2;
  addAccentCard(s, { x: L.MARGIN, y: top, w: sw, h: 1.2, accent: C.PRIMARY, fill: C.WHITE });
  s.addText(steps[0][0], { x: L.MARGIN + 0.3, y: top, w: sw - 0.6, h: 1.2, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.PRIMARY, align: 'center', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  addArrow(s, { x: L.MARGIN + sw, y: top + 0.6, color: C.PURPLE, size: 36 });
  addAccentCard(s, { x: L.MARGIN + sw + 2.0, y: top, w: sw, h: 1.2, accent: C.GREEN, fill: C.WHITE });
  s.addText(steps[1][0], { x: L.MARGIN + sw + 2.3, y: top, w: sw - 0.6, h: 1.2, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.GREEN, align: 'center', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  // 三层价值递进
  const vy = top + 1.4;
  s.addText('三层价值递进', { x: L.MARGIN, y: vy, w: CW, h: 0.38, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const layers = [
    ['个人层', '省时间、稳定输出', '小王周报 Skill', C.PRIMARY],
    ['团队层', '对齐基线、降低差异', 'PR 评审、售后响应', C.CYAN],
    ['组织层', '经验传承、规模化', '8D 质量审核', C.PURPLE],
  ];
  const lh = 0.88, gap = 0.15;
  layers.forEach((l, i) => {
    const y = vy + 0.42 + i * (lh + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: lh, accent: l[3], fill: C.WHITE });
    addTag(s, { x: L.MARGIN + 0.3, y: y + 0.22, text: l[0], color: C.WHITE, bg: l[3], w: 1.2 });
    s.addText(l[1], { x: L.MARGIN + 1.65, y: y + 0.2, w: 4.5, h: 0.5, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', margin: 0 });
    s.addText(l[2], { x: L.MARGIN + 6.3, y: y + 0.2, w: CW - 6.5, h: 0.5, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
  });
  const ty = vy + 0.42 + 3 * (lh + gap) + 0.15;
  s.addText('引出下一页："4 个案例都长不一样，但好 Skill 都有 6 个共同特征。"', { x: L.MARGIN, y: ty, w: CW, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0 });
})();

// P25 好 Skill 的 6 个特征
(function () {
  const s = page('案例区 · 2 min', 25);
  addPageTitle(s, '好 Skill 的 6 个共同特征', '判断"Skill 写得好不好"的尺子——建议截图');
  const top = L.CONTENT_TOP;
  const features = [
    ['① 单一职责', '一个 Skill 只干一件事，别想"全能助手"', C.PRIMARY],
    ['② 输入边界清晰', '知道哪些字段必填、哪些可选、什么算"输入太散"', C.CYAN],
    ['③ 输出格式可校验', '缺一项一眼能看出，不靠运气', C.PURPLE],
    ['④ 可复用', '不绑死某个具体素材，换一份新输入也能跑', C.GREEN],
    ['⑤ 可共享', '别人拿到 Skill 描述，能直接用，不需要你"现场翻译"', C.AMBER],
    ['⑥ 可迭代', '跑出来不对，能回 Chat 改一句话就修好', C.RED],
  ];
  const colW = (CW - 0.5) / 2, ch = 0.95, gap = 0.18;
  features.forEach((f, i) => {
    const r = Math.floor(i / 2), col = i % 2;
    const x = L.MARGIN + col * (colW + 0.5);
    const y = top + r * (ch + gap);
    addAccentCard(s, { x, y, w: colW, h: ch, accent: f[2], fill: C.WHITE });
    s.addText(f[0], { x: x + 0.25, y: y + 0.12, w: 3.0, h: 0.38, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: f[2], align: 'left', valign: 'middle', margin: 0 });
    s.addText(f[1], { x: x + 0.25, y: y + 0.52, w: colW - 0.5, h: 0.38, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'top', lineSpacingMultiple: 1.2, margin: 0 });
  });
  const ty = top + 3 * (ch + gap) + 0.2;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 0.65, accent: C.PRIMARY, fill: C.PRIMARY_LITE, line: 'CCDCF7' });
  s.addText([
    { text: '自检口诀：', options: { bold: true, color: C.PRIMARY } },
    { text: '"一个职责，进得来、出得去、传得开、改得动。"', options: { bold: true, italic: true, color: C.TEXT_TITLE } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0 });
})();

// P26 Skill 模板 · 带回家的填空表
(function () {
  const s = page('案例区 · Skill 模板 · 3 min', 26);
  addPageTitle(s, 'Skill 模板 · 照着填就能用', '一份可直接复制使用的填空式模板——先抄会议纪要版，再仿写自己的');
  const top = L.CONTENT_TOP;
  // 使用 addTable 渲染模板（让学员容易截图带走）
  const rows = [
    ['字段', '填写内容'],
    ['【Skill 名称】（动词 + 对象）', '______'],
    ['【触发句式】', '用 [Skill 名] 处理：[输入]'],
    ['【输入要求】\n必填字段\n可选字段\n输入形式', '______\n______\n（文本 / 文件 / 链接 / 多源）______'],
    ['【指令本体】（分步描述）\n1.\n2.\n3.', '______\n______\n______'],
    ['【输出格式】（结构化定死）', '______\n______'],
    ['【示例】', '一份"好输入" + 对应"好输出"'],
    ['【校验规则】（输出前 Skill 自检）', '______\n______'],
  ];
  const tableData = rows.map((r, ri) => {
    if (ri === 0) return r.map(cell => ({ text: cell, options: { fill: { color: C.PRIMARY }, color: C.WHITE, bold: true, fontSize: SZ.BODY, align: 'left', valign: 'middle' } }));
    const isKey = true;
    return [
      { text: r[0], options: { fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE }, color: C.PRIMARY, bold: true, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } },
      { text: r[1], options: { fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE }, color: C.TEXT_BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle' } },
    ];
  });
  s.addTable(tableData, { x: L.MARGIN, y: top, w: CW, colW: [4.8, 7.43], rowH: [0.4, 0.48, 0.48, 0.78, 0.78, 0.58, 0.48, 0.58], fontFace: F.BODY, border: { type: 'solid', color: C.PRIMARY_SOFT, pt: 0.5 }, margin: [3, 10, 3, 12] });
  const ty = top + 0.4 + 0.48 * 2 + 0.78 * 2 + 0.58 + 0.48 + 0.58 + 0.2;
  s.addText('课堂使用建议：先抄一份会议纪要 Skill 模板，再仿写一个属于自己的。模板就是脚手架——不需要每次从零想。', { x: L.MARGIN, y: ty, w: CW, h: 0.45, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'middle', margin: 0 });
})();

// ============================================================
// 段 6 · 收尾区 · 课堂练习 + 作业 + 答疑（页 27-32 · 17 min）
// ============================================================

// P27 课堂练习
(function () {
  const s = page('收尾区 · 课堂练习 · 5 min', 27);
  addPageTitle(s, '练习 · 5 分钟构思你的第一个 Skill', '本期最重要的"动手时刻"——带着自己的真实场景离场');
  const top = L.CONTENT_TOP;
  // 选题思路
  s.addText('选题思路（任选）', { x: L.MARGIN, y: top, w: CW, h: 0.38, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  const hints = [
    ['你过去一周写过 3 次以上的 prompt 是什么？', C.PRIMARY],
    ['你团队里"做法不一致"最严重的活是什么？', C.CYAN],
    ['你想把谁的经验"复制"出来？', C.PURPLE],
  ];
  const hw = (CW - 0.6) / 3;
  hints.forEach((h, i) => {
    const x = L.MARGIN + i * (hw + 0.3);
    addCard(s, { x, y: top + 0.45, w: hw, h: 1.0, fill: C.BG_GRAY, line: h[1] });
    s.addShape('rect', { x: x + 0.22, y: top + 0.55, w: 0.06, h: 0.8, fill: { color: h[1] }, line: { type: 'none' } });
    s.addText(h[0], { x: x + 0.42, y: top + 0.5, w: hw - 0.62, h: 0.95, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'left', valign: 'middle', lineSpacingMultiple: 1.25, margin: 0 });
  });
  // 要求
  const ry = top + 1.55;
  addAccentCard(s, { x: L.MARGIN, y: ry, w: CW, h: 1.55, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText('任务要求', { x: L.MARGIN + 0.3, y: ry + 0.1, w: CW - 0.6, h: 0.38, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.AMBER, align: 'left', valign: 'middle', margin: 0 });
  addList(s, { x: L.MARGIN + 0.35, y: ry + 0.48, w: CW - 0.7, h: 1.0, mark: 'tick', markColor: C.AMBER, items: [
    '用页 26 的模板，构思（不要求完整定义）一个属于你自己的 Skill',
    '至少填好"Skill 名 + 输入 + 输出 + 一个示例" 4 块',
    '计时 5 分钟 · 讲师巡视 + 随机点 1-2 位现场分享',
  ], size: SZ.SMALL, spaceAfter: 5 });
})();

// P28 课后作业
(function () {
  const s = page('收尾区 · 作业 · 2 min', 28);
  addPageTitle(s, '课后作业 · 让你的 Skill 跑起来', '三步走 · 截止时间：下节课前 24h');
  const top = L.CONTENT_TOP;
  const steps = [
    ['第 1 步 · 完成定义', '把课堂构思的 Skill，按 6 步法在 Chat 里完整定义出来', C.PRIMARY],
    ['第 2 步 · 真实素材跑通', '用 1-2 份真实材料调用 Skill，至少迭代 1 轮', C.CYAN],
    ['第 3 步 · 分享到课程社群', '贴出 Skill 名 + 用途 + 一份输入输出截图', C.GREEN],
  ];
  const colW = (CW - 1.2) / 3, ch = 2.2;
  steps.forEach((st, i) => {
    const x = L.MARGIN + i * (colW + 0.6);
    addAccentCard(s, { x, y: top, w: colW, h: ch, accent: st[2], fill: C.WHITE });
    addNumberCircle(s, { x: x + 0.25, y: top + 0.25, d: 0.55, fill: st[2], text: i + 1 });
    s.addText(st[0], { x: x + 0.95, y: top + 0.22, w: colW - 1.15, h: 0.6, fontFace: F.TITLE, fontSize: SZ.SMALL, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.1, margin: 0 });
    s.addText(st[1], { x: x + 0.3, y: top + 0.98, w: colW - 0.6, h: 1.1, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED, align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0 });
    if (i < 2) addArrow(s, { x: x + colW + 0.1, y: top + ch / 2, size: 26 });
  });
  const ty = top + ch + 0.3;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: CW, h: 1.1, accent: C.PURPLE, fill: 'F2F0FF', line: 'D6CFFB' });
  s.addText([
    { text: '加分项：', options: { bold: true, color: C.PURPLE } },
    { text: '把 Skill 分享给同事，让 ta 也用一次，看看是否"换人也能用"——这是"可共享"的硬考验。能让同事用上，第 4 期毕业作品就成功了一半。', options: { color: C.TEXT_BODY } },
  ], { x: L.MARGIN + 0.3, y: ty, w: CW - 0.6, h: 1.1, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', lineSpacingMultiple: 1.3, margin: 0 });
})();

// P29 Q&A
(function () {
  const s = page('收尾区 · 答疑 · 5 min', 29);
  addPageTitle(s, 'Q&A · 你的问题，现场答', '没人提问时用预设问题破冰');
  const top = L.CONTENT_TOP;
  s.addText('Q&A', { x: L.MARGIN, y: top, w: 3, h: 1.0, fontFace: F.TITLE, fontSize: 56, bold: true, color: C.PRIMARY_SOFT, align: 'left', valign: 'middle', margin: 0 });
  const qs = [
    ['Skill 多了会不会乱？怎么管理？', '建个人 Skill 清单 / 团队共享库，按场景分类命名'],
    ['我的 Skill 跑出来还是不稳定怎么办？', '多半是示例不够 / 校验规则没写——回去补这两个元素'],
    ['团队里有人定义的 Skill 我能直接用吗？', '看权限和场景，原则上鼓励复用，可以在 Skill 描述上基础上调整'],
    ['Skill 和第 4 期的"综合实战"什么关系？', '下期把多个 Skill 串成一条工作流——今天的 Skill 就是那条生产线上的零件'],
  ];
  const qy = top + 1.15, qh = 0.9, gap = 0.18;
  qs.forEach((q, i) => {
    const y = qy + i * (qh + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: qh, accent: C.PRIMARY, fill: C.WHITE });
    s.addText([{ text: 'Q  ', options: { bold: true, color: C.PRIMARY, fontSize: SZ.H3 } }, { text: q[0], options: { bold: true, color: C.TEXT_TITLE, fontSize: SZ.BODY } }],
      { x: L.MARGIN + 0.3, y: y + 0.1, w: CW - 0.6, h: 0.4, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });
    s.addText([{ text: 'A  ', options: { bold: true, color: C.GREEN } }, { text: q[1], options: { color: C.TEXT_MUTED } }],
      { x: L.MARGIN + 0.3, y: y + 0.5, w: CW - 0.6, h: 0.35, fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0 });
  });
})();

// P30 课程地图定位 · 3/4 完成
(function () {
  const s = page('收尾区 · 进度 · 1 min', 30);
  addPageTitle(s, '你在第 3 期 · 已完成', '3/4 完成——"会用 → 用熟 → 能定义"三阶已通过');
  addTimeline(s, { x: L.MARGIN, y: L.CONTENT_TOP + 0.3, w: CW, done: 2, current: null });
  const ty = L.CONTENT_TOP + 0.3 + 2.4;
  // 三阶成就感条
  const badges = [['第 1 期 ✓ 会用', C.GREEN], ['第 2 期 ✓ 用熟', C.GREEN], ['第 3 期 ✓ 能定义', C.GREEN]];
  const bw = (CW - 0.6) / 3;
  badges.forEach((b, i) => {
    const x = L.MARGIN + i * (bw + 0.3);
    s.addShape('roundRect', { x, y: ty, w: bw, h: 0.65, rectRadius: 0.1, fill: { color: C.GREEN }, line: { type: 'none' } });
    s.addText(b[0], { x, y: ty, w: bw, h: 0.65, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.WHITE, align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('今天起，你不再只是 Hermes 的用户，你也是它的"编排者"。', { x: L.MARGIN, y: ty + 0.85, w: CW, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0 });
})();

// P31 下节预告
(function () {
  const s = page('收尾区 · 预告 · 2 min', 31);
  addPageTitle(s, '下节课 · 第 4 期 · 综合实战 & 毕业作品', '第 4 期把前三期串起来——多个 Skill 组成一条工作流');
  const top = L.CONTENT_TOP;
  addAccentCard(s, { x: L.MARGIN, y: top, w: CW, h: 1.5, accent: C.PURPLE, fill: 'F2F0FF', line: 'D6CFFB' });
  s.addText('"第 4 期把前三期串起来——多个 Skill 组成一条工作流，做出你的毕业作品。今天定义的 Skill，下节课要被你串成生产线。"',
    { x: L.MARGIN + 0.4, y: top, w: CW - 0.8, h: 1.5, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.35, margin: 0 });
  const py = top + 1.75;
  addCard(s, { x: L.MARGIN, y: py, w: CW, h: 1.5, fill: C.BG_GRAY, line: C.PRIMARY_SOFT });
  s.addText('课后准备', { x: L.MARGIN + 0.3, y: py + 0.15, w: CW - 0.6, h: 0.38, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: C.PRIMARY, align: 'left', valign: 'middle', margin: 0 });
  addList(s, { x: L.MARGIN + 0.35, y: py + 0.55, w: CW - 0.7, h: 0.9, mark: 'tick', items: [
    '把今天作业里的 Skill 跑稳（至少迭代 1 轮）',
    '想一想"如果再加一个上游 Skill 和一个下游 Skill，能完整解决你哪个工作场景？"',
  ], size: SZ.BODY, spaceAfter: 8 });
})();

// P32 本期小结 · 三个 takeaway
(function () {
  const s = page('收尾区 · 小结 · 2 min', 32);
  addPageTitle(s, '三个 takeaway', '本期的"考点"——带学员齐念一遍');
  const top = L.CONTENT_TOP;
  const tk = [
    ['认知', 'Skill = 把"反复用的做法"打包给 Hermes 执行 + 给团队复用', '', C.PRIMARY],
    ['能力', '6 步法 / 6 元素 / 6 特征——三套尺子用一辈子', '定义→调用→迭代→分享', C.CYAN],
    ['行动', '重复 3 次以上 = 立刻打包；定义 → 跑 → 改 → 分享，4 个动作循环', '', C.GREEN],
  ];
  const ch = 1.4, gap = 0.25;
  tk.forEach((t, i) => {
    const y = top + i * (ch + gap);
    addAccentCard(s, { x: L.MARGIN, y, w: CW, h: ch, accent: t[3], fill: C.WHITE });
    addNumberCircle(s, { x: L.MARGIN + 0.3, y: y + 0.42, d: 0.55, fill: t[3], text: i + 1 });
    s.addText(t[0], { x: L.MARGIN + 1.05, y: y + 0.2, w: 1.4, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, bold: true, color: t[3], align: 'left', valign: 'middle', margin: 0 });
    s.addText(t[1], { x: L.MARGIN + 1.05, y: y + 0.58, w: 8.5, h: 0.65, fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_TITLE, align: 'left', valign: 'middle', lineSpacingMultiple: 1.15, margin: 0 });
    if (t[2]) s.addText(t[2], { x: L.MARGIN + 9.7, y: y + 0.2, w: CW - 9.9, h: ch - 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, italic: true, color: C.TEXT_MUTED, align: 'left', valign: 'middle', lineSpacingMultiple: 1.2, margin: 0 });
  });
})();

// ============================================================
// 段 7 · 封底（页 33 · 1 min）
// ============================================================

// P33 课程结束页
(function () {
  const s = darkPage();
  orbs(s);
  s.addText('谢谢', { x: 0, y: 1.4, w: L.W, h: 0.8, fontFace: F.TITLE, fontSize: 44, bold: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('下周三 19:00 见', { x: 0, y: 2.25, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  // 4 句收束语
  const tags = ['识别重复', '定义打包', '迭代稳定', '共享传承'];
  const tw = 2.2, gap = 0.35, totalW = tw * 4 + gap * 3, sx = (L.W - totalW) / 2;
  tags.forEach((t, i) => {
    const x = sx + i * (tw + gap);
    s.addShape('roundRect', { x, y: 3.3, w: tw, h: 0.65, rectRadius: 0.1, fill: { color: C.BG_DARK_2 }, line: { color: '5B8DEF', width: 1 } });
    s.addText(t, { x, y: 3.3, w: tw, h: 0.65, fontFace: F.BODY, fontSize: SZ.BODY, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  });
  s.addText('第 1 期你会用了，第 2 期你用熟了，第 3 期你来定义；第 4 期，你来交付', { x: 0, y: 4.35, w: L.W, h: 0.5, fontFace: F.BODY, fontSize: SZ.H3, italic: true, color: C.TEXT_ON_DARK, align: 'center', valign: 'middle', margin: 0 });
  s.addText('扫码进入课程社群 · 提交本期 Skill 作业', { x: 0, y: 5.3, w: L.W, h: 0.4, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'center', valign: 'middle', margin: 0 });
  addFooter(s, pres, { section: '封底', page: 33, total: TOTAL, onDark: true });
})();

const out = process.argv[2] || 'output/session-03.pptx';
pres.writeFile({ fileName: out }).then(() => console.log('✓ 已生成 33 页:', out));
