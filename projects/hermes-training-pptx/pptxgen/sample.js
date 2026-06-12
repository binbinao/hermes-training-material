/**
 * sample.js — 样板页（4 页）：封面 / 概念页 / Demo页 / 案例页
 * 用于风格确认。确认后扩展为完整 31 页。
 *
 * 内容取自 outline.md（session-01）
 */

const pptxgen = require('pptxgenjs');
const {
  C, F, SZ, L,
  addFooter, addPageTitle, addCard, addAccentCard, addTag, addNumberCircle,
} = require('./components');

const pres = new pptxgen();
pres.defineLayout({ name: 'WIDE', width: L.W, height: L.H });
pres.layout = 'WIDE';
pres.author = 'Hermes 培训';
pres.title = '认识 Hermes Agent · 第 1 期（样板）';

const TOTAL = 31;

// ============================================================
// 样板 1 · 封面（P01）
// ============================================================
function coverSlide() {
  const s = pres.addSlide();
  s.background = { color: C.BG_DARK };

  // 深蓝渐变上端色块（用半透明矩形近似）
  s.addShape('rect', { x: 0, y: 0, w: L.W, h: 3.0, fill: { color: C.BG_DARK_2 }, line: { type: 'none' } });

  // 右上腾讯蓝光块（装饰）
  s.addShape('oval', { x: L.W - 3.2, y: -1.4, w: 4.2, h: 4.2, fill: { color: C.PRIMARY, transparency: 72 }, line: { type: 'none' } });
  s.addShape('oval', { x: -1.6, y: L.H - 2.6, w: 3.6, h: 3.6, fill: { color: C.PURPLE, transparency: 80 }, line: { type: 'none' } });

  // 期次徽章
  addTag(s, { x: L.MARGIN, y: 1.2, text: '第 1 期 · 共 4 期', color: C.WHITE, bg: C.PRIMARY, w: 2.3, h: 0.4 });

  // 主标题
  s.addText([
    { text: '认识 ', options: { color: C.TEXT_ON_DARK } },
    { text: 'Hermes Agent', options: { color: '5B8DEF' } },
  ], {
    x: L.MARGIN, y: 2.05, w: 11, h: 1.0,
    fontFace: F.TITLE, fontSize: SZ.COVER_TITLE, bold: true, align: 'left', valign: 'middle', margin: 0,
  });
  s.addText('从一次性问答 → 到可复用的 AI 工作流', {
    x: L.MARGIN, y: 3.05, w: 11, h: 0.5,
    fontFace: F.BODY, fontSize: SZ.COVER_SUB, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0,
  });

  // 三个要点卡
  const pts = [
    ['90 分钟 · 4 个现场 Demo', '边讲边演，看真实效果'],
    ['全程不写一行代码', '中文说人话就行'],
    ['课后带走 3 招', '可复用的信息处理工作流'],
  ];
  const cw = 3.62, gap = 0.32, startX = L.MARGIN, cy = 4.25, ch = 1.3;
  pts.forEach((p, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', {
      x, y: cy, w: cw, h: ch, rectRadius: 0.08,
      fill: { color: C.BG_DARK_2 }, line: { color: '2B3E70', width: 1 },
    });
    s.addShape('rect', { x: x + 0.25, y: cy + 0.3, w: 0.06, h: 0.7, fill: { color: '5B8DEF' }, line: { type: 'none' } });
    s.addText(p[0], {
      x: x + 0.45, y: cy + 0.22, w: cw - 0.65, h: 0.5,
      fontFace: F.TITLE, fontSize: SZ.H3, bold: true, color: C.TEXT_ON_DARK, align: 'left', valign: 'middle', margin: 0,
    });
    s.addText(p[1], {
      x: x + 0.45, y: cy + 0.72, w: cw - 0.65, h: 0.4,
      fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'top', margin: 0,
    });
  });

  // 底部课程信息
  s.addText('每周三 19:00 – 20:30   ·   共 4 期   ·   讲师 + 助教全程答疑', {
    x: L.MARGIN, y: 6.3, w: 11, h: 0.4,
    fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_ON_DARK_MUTED, align: 'left', valign: 'middle', margin: 0,
  });
  return s;
}

// ============================================================
// 样板 2 · 概念页（P08 · 5 词速记表）
// ============================================================
function conceptSlide() {
  const s = pres.addSlide();
  s.background = { color: C.BG_LIGHT };
  addPageTitle(s, '5 个核心概念 · 一张表记牢', '把 Hermes 当一个新来的、很聪明的实习生');

  const rows = [
    ['概念', '一句话', '类比'],
    ['Agent', '会办事的数字员工', '能干活的实习生'],
    ['Chat', '自然语言交代任务', '发消息布置工作'],
    ['Skill', '打包的标准动作', '学会的固定流程'],
    ['上下文记忆', '记得本次对话', '不失忆的同事'],
    ['校验机制', '给依据但要复核', '初稿需签字'],
  ];

  const tableData = rows.map((r, ri) => r.map((cell, ci) => {
    if (ri === 0) {
      return { text: cell, options: { fill: { color: C.PRIMARY }, color: C.WHITE, bold: true, fontSize: SZ.H3, align: ci === 0 ? 'left' : 'left', valign: 'middle' } };
    }
    const isKey = ci === 0;
    return {
      text: cell,
      options: {
        fill: { color: ri % 2 === 0 ? C.BG_GRAY : C.WHITE },
        color: isKey ? C.PRIMARY : C.TEXT_BODY,
        bold: isKey, fontSize: isKey ? SZ.BODY : SZ.BODY,
        align: 'left', valign: 'middle',
      },
    };
  }));

  s.addTable(tableData, {
    x: L.MARGIN, y: L.CONTENT_TOP, w: L.W - 2 * L.MARGIN,
    colW: [3.0, 4.4, 4.53],
    rowH: [0.55, 0.62, 0.62, 0.62, 0.62, 0.62],
    fontFace: F.BODY,
    border: { type: 'solid', color: C.PRIMARY_SOFT, pt: 0.5 },
    margin: [4, 10, 4, 14],
  });

  // 底部提示条
  const ty = L.CONTENT_TOP + 0.55 + 0.62 * 5 + 0.25;
  addAccentCard(s, { x: L.MARGIN, y: ty, w: L.W - 2 * L.MARGIN, h: 0.7, accent: C.AMBER, fill: 'FFF8E8', line: 'F3E0B5' });
  s.addText([
    { text: '记忆口诀：', options: { bold: true, color: C.TEXT_TITLE } },
    { text: 'Agent 是"谁"在干，Chat 是"怎么"交代，Skill 是"沉淀"下来的本事。', options: { color: C.TEXT_BODY } },
  ], {
    x: L.MARGIN + 0.3, y: ty, w: L.W - 2 * L.MARGIN - 0.5, h: 0.7,
    fontFace: F.BODY, fontSize: SZ.BODY, align: 'left', valign: 'middle', margin: 0,
  });

  addFooter(s, pres, { section: '概念区 · 听懂 Hermes', page: 8, total: TOTAL });
  return s;
}

// ============================================================
// 样板 3 · Demo 页（P09 · 把"乱糟糟"变"可执行"）
// ============================================================
function demoSlide() {
  const s = pres.addSlide();
  s.background = { color: C.BG_LIGHT };
  addPageTitle(s, 'Demo 1 · 你的"乱糟糟"丢进来试试', '现场演示 · 一段大白话 → 结构化 todo 清单');

  const colW = (L.W - 2 * L.MARGIN - 0.5) / 2;
  const top = L.CONTENT_TOP;
  const bodyH = 4.0;

  // 左：输入
  addAccentCard(s, { x: L.MARGIN, y: top, w: colW, h: bodyH, accent: C.PRIMARY, fill: C.WHITE });
  addTag(s, { x: L.MARGIN + 0.25, y: top + 0.22, text: '你随口说的', color: C.PRIMARY, bg: C.PRIMARY_LITE, w: 1.7 });
  s.addText(
    '"下周要办个 20 人的部门团建，预算 1 万，要订场地、安排交通、定餐、买点小礼品，周五前给领导一个方案。"',
    {
      x: L.MARGIN + 0.3, y: top + 0.75, w: colW - 0.6, h: bodyH - 1.1,
      fontFace: F.BODY, fontSize: SZ.BODY, color: C.TEXT_BODY, italic: true,
      align: 'left', valign: 'top', lineSpacingMultiple: 1.3, margin: 0,
    }
  );

  // 中间箭头
  s.addText('→', {
    x: L.MARGIN + colW, y: top + bodyH / 2 - 0.4, w: 0.5, h: 0.8,
    fontFace: F.TITLE, fontSize: 32, bold: true, color: C.PRIMARY, align: 'center', valign: 'middle', margin: 0,
  });

  // 右：输出
  const rx = L.MARGIN + colW + 0.5;
  addAccentCard(s, { x: rx, y: top, w: colW, h: bodyH, accent: C.GREEN, fill: 'F1FBF7', line: 'C9EDDF' });
  addTag(s, { x: rx + 0.25, y: top + 0.22, text: 'Hermes 给的', color: C.GREEN, bg: 'DCF4EA', w: 1.9 });
  const items = [
    '场地预订 — 行政小李 · 周三前',
    '交通安排 — 行政小李 · 周三前',
    '餐饮预订 — 你本人 · 周四前',
    '礼品采购 — 助理小张 · 周四前',
    '方案撰写汇总 — 你本人 · 周五前',
  ];
  s.addText(
    items.map((t, i) => ({ text: t, options: { bullet: { code: '2713', indent: 18 }, color: C.TEXT_BODY, breakLine: true, paraSpaceAfter: 8 } })),
    {
      x: rx + 0.35, y: top + 0.8, w: colW - 0.7, h: bodyH - 1.1,
      fontFace: F.BODY, fontSize: SZ.BODY, valign: 'top', margin: 0,
    }
  );

  // 底部看点
  const ty = top + bodyH + 0.25;
  s.addText([
    { text: '看点：', options: { bold: true, color: C.PRIMARY } },
    { text: '输入越随意，它越能帮你理清楚——一段话自动拆成有结构、有分工、有截止的可执行清单。', options: { color: C.TEXT_MUTED } },
  ], {
    x: L.MARGIN, y: ty, w: L.W - 2 * L.MARGIN, h: 0.5,
    fontFace: F.BODY, fontSize: SZ.SMALL, align: 'left', valign: 'middle', margin: 0,
  });

  addFooter(s, pres, { section: '概念区 · Demo · 3 min', page: 9, total: TOTAL });
  return s;
}

// ============================================================
// 样板 4 · 案例页（P21 · 车企助理 Skill）
// ============================================================
function caseSlide() {
  const s = pres.addSlide();
  s.background = { color: C.BG_LIGHT };
  addPageTitle(s, '案例 · 某车企「助理 Skill」', '行业实战 · 重复的多步骤操作，最适合打包成 Skill');

  const top = L.CONTENT_TOP;
  const colW = (L.W - 2 * L.MARGIN - 0.6) / 3;
  const blocks = [
    { tag: '痛点', color: C.RED, bg: 'FDEEEF', line: 'F5CDD0', lines: ['领导群里一句"下午 3 点开会"', '要手动建会议、拉人、写文档、', '发邮件、建待办', '——一套下来 15-20 分钟'] },
    { tag: '方案', color: C.PRIMARY, bg: C.PRIMARY_LITE, line: 'CCDCF7', lines: ['企微群里对 Hermes 说一句话', '自动串联四个系统：', '建会议 + 建文档', '+ 发邮件 + 建待办'] },
    { tag: '效果', color: C.GREEN, bg: 'F1FBF7', line: 'C9EDDF', lines: ['20 分钟 → 15 秒', '效率约 80 倍', '一次配置，长期复用'] },
  ];
  const bodyH = 3.0;
  blocks.forEach((b, i) => {
    const x = L.MARGIN + i * (colW + 0.3);
    addAccentCard(s, { x, y: top, w: colW, h: bodyH, accent: b.color, fill: b.bg, line: b.line });
    addTag(s, { x: x + 0.25, y: top + 0.22, text: b.tag, color: C.WHITE, bg: b.color, w: 1.0 });
    s.addText(
      b.lines.map((t, li) => ({ text: t, options: { breakLine: true, paraSpaceAfter: 4 } })),
      { x: x + 0.3, y: top + 0.75, w: colW - 0.6, h: bodyH - 1.0, fontFace: F.BODY, fontSize: SZ.SMALL, color: C.TEXT_BODY, valign: 'top', lineSpacingMultiple: 1.25, margin: 0 }
    );
  });

  // 大数字强调
  const ny = top + bodyH + 0.35;
  s.addShape('roundRect', { x: L.MARGIN, y: ny, w: L.W - 2 * L.MARGIN, h: 1.15, rectRadius: 0.1, fill: { color: C.BG_DARK }, line: { type: 'none' } });
  s.addText('80×', { x: L.MARGIN + 0.4, y: ny, w: 2.5, h: 1.15, fontFace: F.TITLE, fontSize: SZ.STAT, bold: true, color: '5B8DEF', align: 'center', valign: 'middle', margin: 0 });
  s.addText([
    { text: '效率提升 80 倍', options: { bold: true, color: C.TEXT_ON_DARK, fontSize: SZ.H2, breakLine: true } },
    { text: '从"我来做这一连串操作"到"我说一句、它替我做完"', options: { color: C.TEXT_ON_DARK_MUTED, fontSize: SZ.SMALL } },
  ], { x: L.MARGIN + 3.1, y: ny, w: L.W - 2 * L.MARGIN - 3.5, h: 1.15, fontFace: F.BODY, align: 'left', valign: 'middle', margin: 0 });

  addFooter(s, pres, { section: '案例区 · 真实场景 · 4 min', page: 21, total: TOTAL });
  return s;
}

coverSlide();
conceptSlide();
demoSlide();
caseSlide();

const out = process.argv[2] || 'sample.pptx';
pres.writeFile({ fileName: out }).then(() => {
  console.log('✓ 样板已生成:', out);
});
