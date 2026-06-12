/**
 * components.js — 可复用幻灯片组件（绘制逻辑层）
 *
 * 组件只描述"怎么画"，所有配色 / 字号 / 版式从 style.js 取。
 */

const S = require('./style');
const C = S.color, F = S.font, SZ = S.size, L = S.layout;

// 页脚章节标识 + 页码
function addFooter(slide, pres, { section = '', page = 1, total = 31, onDark = false } = {}) {
  const muted = onDark ? C.TEXT_ON_DARK_MUTED : C.TEXT_DIM;
  if (section) {
    slide.addText(section, {
      x: L.MARGIN, y: L.FOOT_Y, w: 8, h: 0.3,
      fontFace: F.BODY, fontSize: SZ.TINY, color: muted, align: 'left', valign: 'middle', margin: 0,
    });
  }
  slide.addText(`${String(page).padStart(2, '0')} / ${total}`, {
    x: L.W - L.MARGIN - 2, y: L.FOOT_Y, w: 2, h: 0.3,
    fontFace: F.MONO, fontSize: SZ.TINY, color: muted, align: 'right', valign: 'middle', margin: 0,
  });
}

// 内页标题区（主标题 + 可选副标题），左侧腾讯蓝竖条
function addPageTitle(slide, title, sub) {
  // 蓝色竖条
  slide.addShape('rect', {
    x: L.MARGIN, y: L.TITLE_Y + 0.02, w: 0.09, h: 0.52,
    fill: { color: C.PRIMARY }, line: { type: 'none' },
  });
  slide.addText(title, {
    x: L.MARGIN + 0.22, y: L.TITLE_Y, w: L.W - 2 * L.MARGIN - 0.22, h: 0.6,
    fontFace: F.TITLE, fontSize: SZ.H1, bold: true, color: C.TEXT_TITLE,
    align: 'left', valign: 'middle', margin: 0,
  });
  if (sub) {
    slide.addText(sub, {
      x: L.MARGIN + 0.22, y: L.SUB_Y, w: L.W - 2 * L.MARGIN - 0.22, h: 0.4,
      fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_MUTED,
      align: 'left', valign: 'middle', margin: 0,
    });
  }
}

// 圆角卡片
function addCard(slide, { x, y, w, h, fill = C.BG_GRAY, line = C.PRIMARY_SOFT, lineW = 1, radius = 0.1, shadow = false }) {
  const opts = {
    x, y, w, h, rectRadius: radius,
    fill: { color: fill },
    line: line ? { color: line, width: lineW } : { type: 'none' },
  };
  if (shadow) opts.shadow = { type: 'outer', color: '0A1B3D', blur: 8, offset: 3, angle: 90, opacity: 0.10 };
  slide.addShape('roundRect', opts);
}

// 顶部色条卡片（左侧粗竖条强调），用 RECTANGLE 保证竖条对齐
function addAccentCard(slide, { x, y, w, h, accent = C.PRIMARY, fill = C.WHITE, line = C.PRIMARY_SOFT }) {
  slide.addShape('rect', {
    x, y, w, h, fill: { color: fill },
    line: line ? { color: line, width: 1 } : { type: 'none' },
    shadow: { type: 'outer', color: '0A1B3D', blur: 7, offset: 2, angle: 90, opacity: 0.08 },
  });
  slide.addShape('rect', {
    x, y, w: 0.08, h, fill: { color: accent }, line: { type: 'none' },
  });
}

// 标签 / 徽章
function addTag(slide, { x, y, text, color = C.PRIMARY, bg = C.PRIMARY_LITE, w, h = 0.34 }) {
  const width = w || Math.max(1.0, text.length * 0.16 + 0.3);
  slide.addShape('roundRect', {
    x, y, w: width, h, rectRadius: 0.06,
    fill: { color: bg }, line: { type: 'none' },
  });
  slide.addText(text, {
    x, y, w: width, h, fontFace: F.BODY, fontSize: SZ.TINY, bold: true,
    color, align: 'center', valign: 'middle', margin: 0,
  });
  return width;
}

// 圆形图标底（数字 / emoji 占位）
function addNumberCircle(slide, { x, y, d = 0.5, fill = C.PRIMARY, text = '1', textColor = C.WHITE, size = SZ.BODY }) {
  slide.addShape('oval', { x, y, w: d, h: d, fill: { color: fill }, line: { type: 'none' } });
  slide.addText(String(text), {
    x, y, w: d, h: d, fontFace: F.TITLE, fontSize: size, bold: true,
    color: textColor, align: 'center', valign: 'middle', margin: 0,
  });
}

// 带符号的列表（tick=勾 / cross=叉 / dot=圆点）
function addList(slide, { x, y, w, h, items, mark = 'dot', color = C.TEXT_BODY, markColor, size = SZ.BODY, spaceAfter = 8, lineMul = 1.25 }) {
  const codeMap = { tick: '2713', cross: '2715', dot: '25CF' };
  const code = codeMap[mark] || '25CF';
  const mc = markColor || (mark === 'tick' ? C.GREEN : mark === 'cross' ? C.RED : C.PRIMARY);
  slide.addText(
    items.map((t) => ({
      text: t,
      options: { bullet: { code, indent: 20 }, color, breakLine: true, paraSpaceAfter: spaceAfter },
    })),
    { x, y, w, h, fontFace: F.BODY, fontSize: size, valign: 'top', lineSpacingMultiple: lineMul, margin: 0, color: mc },
  );
}

// 4 期时间线（current=当前高亮索引 0-3，done=已完成索引）
function addTimeline(slide, { x, y, w, current = null, done = null }) {
  const n = 4;
  const labels = ['认识 Hermes\n+ 日常信息处理', '文档生产\n+ 数据流程', '定义你的 Skill', '综合实战\n毕业作品'];
  const seg = w / n;
  const cy = y + 0.42;
  // 连接线
  slide.addShape('line', { x: x + seg * 0.5, y: cy + 0.42, w: w - seg, h: 0, line: { color: C.PRIMARY_SOFT, width: 2, dashType: 'dash' } });
  for (let i = 0; i < n; i++) {
    const cx = x + seg * i + seg / 2;
    const isCur = i === current, isDone = i === done;
    const d = isCur ? 0.95 : 0.8;
    const fill = isCur ? C.PRIMARY : isDone ? C.GREEN : C.BG_GRAY;
    const line = isCur ? C.PRIMARY : isDone ? C.GREEN : C.PRIMARY_SOFT;
    slide.addShape('oval', { x: cx - d / 2, y: cy + 0.42 - d / 2, w: d, h: d, fill: { color: fill }, line: { color: line, width: isCur || isDone ? 0 : 1 } });
    slide.addText(isDone ? '✓' : String(i + 1), {
      x: cx - d / 2, y: cy + 0.42 - d / 2, w: d, h: d,
      fontFace: F.TITLE, fontSize: isCur ? SZ.H2 : SZ.H3, bold: true,
      color: (isCur || isDone) ? C.WHITE : C.TEXT_MUTED, align: 'center', valign: 'middle', margin: 0,
    });
    const lblColor = isCur ? C.PRIMARY : isDone ? C.GREEN : C.TEXT_MUTED;
    slide.addText(`第 ${i + 1} 期${isCur ? ' · 现在' : isDone ? ' ✓' : ''}`, {
      x: cx - seg / 2, y: cy + 1.0, w: seg, h: 0.3,
      fontFace: F.MONO, fontSize: SZ.TINY, bold: isCur || isDone, color: lblColor, align: 'center', valign: 'middle', margin: 0,
    });
    slide.addText(labels[i], {
      x: cx - seg / 2 + 0.1, y: cy + 1.32, w: seg - 0.2, h: 0.7,
      fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, align: 'center', valign: 'top', lineSpacingMultiple: 1.15, margin: 0,
    });
  }
}

// 中央箭头（横向）
function addArrow(slide, { x, y, color = C.PRIMARY, size = 32 }) {
  slide.addText('→', { x, y: y - 0.4, w: 0.5, h: 0.8, fontFace: F.TITLE, fontSize: size, bold: true, color, align: 'center', valign: 'middle', margin: 0 });
}

module.exports = {
  S, C, F, SZ, L,
  addFooter, addPageTitle, addCard, addAccentCard, addTag, addNumberCircle,
  addList, addTimeline, addArrow,
};
