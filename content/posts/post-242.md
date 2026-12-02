---
title: ""
date: "2026-11-25T07:48:23+00:00"
lastmod: "2026-11-26T08:13:51+00:00"
categories: ["uncategorized"]
summary: "面向模型的运动健康 AI 评测 让运动健康 AI 的能力可衡量、可比较、可改进。 MOVEBENCH 源自 Keep 十余年的运动健康内容实践，为运动健康 AI 提供科学的评测基准与数据。以真实场景识别模型的能力短板，以专业标准支持模型迭代，帮助模型团队持续提升运动健康专业能力与实践指导能力。欢迎阅读文章的英文版。… "
---
{{< rawhtml >}}
<style data-wp-block-html="css">
/* MoveBench / Twenty Twenty-Three default style adaptation.
 * Load AFTER the original embed CSS. Scoped to .mbwp only.
 * No content, links, chart values, or structured data changes.
 */
.mbwp.mbwp {
  --bg: #000000;
  --panel: #e8eaed;
  --line: #e8eaed;
  --text: #000000;
  --muted: #5f6368;
  --lime: #00d084;
  --green: #303134;
  --orange: #303134;
  --mb-space-30: clamp(1.5rem, 5vw, 2rem);
  --mb-space-40: clamp(1.8rem, 1.8rem + ((1vw - .48rem) * 2.885), 3rem);
  --mb-space-50: clamp(2.5rem, 8vw, 4.5rem);
  --mb-small: clamp(.875rem, .83rem + .2vw, 1rem);
  --mb-body: clamp(1rem, .95rem + .2vw, 1.125rem);
  width: 100%; max-width: 100%; min-width: 0;
  margin: 0 auto; transform: none;
  background: var(--bg); color: var(--text);
  font-family: var(--mb-font);
  font-size: var(--mb-body); font-weight: 400; line-height: 1.6;
  text-align: left; overflow-wrap: break-word;
  container-name: movebench; container-type: inline-size;
}
.mbwp.mbwp *, .mbwp.mbwp *::before, .mbwp.mbwp *::after { box-sizing: border-box; }
.mbwp.mbwp .book { width: 100%; max-width: none; margin: 0; background: #e8eaed; box-shadow: none; overflow: visible; }
.mbwp.mbwp :is(h1,h2,h3,h4,p,ol,ul,figure) { margin: 0; }
.mbwp.mbwp :is(h1,h2,h3,h4) { color: #000000; font-weight: 400; letter-spacing: 0; text-wrap: pretty; }
.mbwp.mbwp h2 { font-size: clamp(1.75rem, 3.8vw, 3.25rem); line-height: 1.3; margin-bottom: 1.5rem; }
.mbwp.mbwp h3 { font-size: clamp(1.125rem, 1.7vw, 1.5rem); line-height: 1.45; margin-bottom: .75rem; }
.mbwp.mbwp p { line-height: 1.8; }
.mbwp.mbwp a { color: var(--green); text-decoration: underline; text-underline-offset: .2em; text-decoration-thickness: 1px; }
.mbwp.mbwp a:hover { color: #000000; text-decoration: none; }
.mbwp.mbwp a:active { color: var(--green); }
.mbwp.mbwp :is(a,button):focus-visible { outline: 2px dashed var(--green); outline-offset: 5px; text-decoration: underline dashed; }
.mbwp.mbwp :is(.hero,.facts,.contact,.footer) { padding-inline: var(--mb-space-30); }
.mbwp.mbwp .content { padding: 0 var(--mb-space-30); }
.mbwp.mbwp .hero { padding-block: var(--mb-space-50); background: #e8eaed; border-bottom: 1px solid var(--line); isolation: isolate; }
.mbwp.mbwp .hero::after { height: 3px; background: var(--lime); }
.mbwp.mbwp .hero-art { right: -130px; top: 45px; width: 400px; height: 400px; opacity: .12; }
.mbwp.mbwp .hero-art g[stroke] { stroke: var(--green); }
.mbwp.mbwp .hero-art g[fill] { fill: var(--green); }
.mbwp.mbwp .hero-art path[fill] { fill: var(--green); }
.mbwp.mbwp .kicker { color: var(--green); font-size: var(--mb-small); letter-spacing: .06em; margin: 0 0 1.5rem; }
.mbwp.mbwp .hero .definition { max-width: 100%; color: #000000; font-size: clamp(1.875rem, 4.4vw, 3.625rem); font-weight: 400; line-height: 1.3; margin: 0; text-wrap: pretty; }
.mbwp.mbwp .hero .description { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; margin: 1.5rem 0 0; }
.mbwp.mbwp .hero-actions { gap: 1.5rem; margin-top: 1.5rem; }
.mbwp.mbwp .hero-actions small { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .facts { grid-template-columns: repeat(4,minmax(0,1fr)); gap: 1.5rem; padding-block: var(--mb-space-40); border-color: var(--line); align-items: start; }
.mbwp.mbwp .fact + .fact { padding-left: 1.5rem; border-left: 1px solid var(--line); }
.mbwp.mbwp .fact strong { color: #000000; font-size: clamp(2.25rem, 4vw, 3.625rem); font-weight: 400; line-height: 1.2; letter-spacing: -.025em; font-variant-numeric: tabular-nums; }
.mbwp.mbwp .fact span { display: block; color: #000000; font-size: var(--mb-body); margin: .75rem 0 0; }
.mbwp.mbwp .fact p { font-size: var(--mb-small); color: var(--muted); margin-top: .5rem; line-height: 1.7; }
.mbwp.mbwp .section { padding-block: var(--mb-space-50); border-color: var(--line); scroll-margin-top: 2rem; }
.mbwp.mbwp .section-top { margin-bottom: 1.5rem; gap: .75rem; align-items: baseline; }
.mbwp.mbwp .number { font-size: var(--mb-small); color: var(--green); letter-spacing: .02em; }
.mbwp.mbwp .section-top small { color: var(--muted); font-size: .75rem; line-height: 1.6; letter-spacing: .1em; }
.mbwp.mbwp .muted { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .capabilities { margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .capabilities article { grid-template-columns: 4rem minmax(10rem, .8fr) minmax(0,1.4fr); gap: 1.5rem; padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .capabilities article > span { color: var(--green); font-size: var(--mb-small); letter-spacing: .03em; padding-top: .2rem; }
.mbwp.mbwp .capabilities h3 { font-size: 1.25rem; margin: 0; }
.mbwp.mbwp .capabilities p { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; }
.mbwp.mbwp .scope { background: var(--panel); border-left: 1px solid var(--green); margin-top: var(--mb-space-40); padding: var(--mb-space-30); }
.mbwp.mbwp .scope h3 { color: #000000; font-size: 1.5rem; }
.mbwp.mbwp .task-types { grid-template-columns: repeat(2,minmax(0,1fr)); gap: .75rem 2rem; margin: 1.5rem 0; }
.mbwp.mbwp .task-types li { color: #000000; font-size: var(--mb-body); border-color: var(--line); line-height: 1.7; padding-bottom: .75rem; gap: .75rem; }
.mbwp.mbwp .task-types li::before { color: var(--green); font-size: var(--mb-small); min-width: 1.5rem; }
.mbwp.mbwp .scope small { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .evidence { grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 2rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .chart { background: transparent; border-color: var(--line); padding: 1.5rem 0; }
.mbwp.mbwp .chart-title { color: #000000; font-size: var(--mb-body); margin-bottom: 1.5rem; }
.mbwp.mbwp .bar-row { grid-template-columns: 5em minmax(0,1fr) 3em; font-size: var(--mb-small); gap: .75rem; padding: .5rem 0; margin: .75rem 0; }
.mbwp.mbwp .track { height: 12px; background: #e8eaed; border-radius: 0; }
.mbwp.mbwp .fill { background: #9aa0a6; }
.mbwp.mbwp .fill.highlight { background: var(--green); }
.mbwp.mbwp .bar-row b { font-size: var(--mb-small); font-weight: 500; color: #000000; font-variant-numeric: tabular-nums; }
.mbwp.mbwp .finding { border-color: var(--line); padding-left: 2rem; }
.mbwp.mbwp .finding-label { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .finding h3 { font-size: 1.5rem; margin: .75rem 0; }
.mbwp.mbwp .finding p { font-size: var(--mb-body); line-height: 1.8; color: var(--muted); }
.mbwp.mbwp .spe-summary { color: var(--green); font-size: var(--mb-body); margin-bottom: .75rem; }
.mbwp.mbwp .methods { grid-template-columns: minmax(260px,.8fr) minmax(0,1.5fr); gap: 2.5rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .pyramid { width: 100%; max-width: 360px; margin: auto; gap: .5rem; }
.mbwp.mbwp .tier { padding: 1.25rem .5rem; border-color: var(--line); font-size: 1.125rem; line-height: 1.5; }
.mbwp.mbwp .tier small { font-size: .875rem; letter-spacing: 0; margin-top: .25rem; line-height: 1.5; }
.mbwp.mbwp .tier.top { width: 68%; color: #000000; background: #e8eaed; }
.mbwp.mbwp .tier.middle { width: 84%; color: #000000; background: #e8eaed; }
.mbwp.mbwp .tier.base { width: 100%; color: #000000; background: var(--lime); }
.mbwp.mbwp .method-list > div { padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .method-list h3 { font-size: 1.25rem; margin-bottom: .5rem; }
.mbwp.mbwp .method-list p { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; }
.mbwp.mbwp .mini-flow { margin-top: var(--mb-space-40); padding: 1.25rem 1.5rem; gap: .75rem; background: var(--panel); color: #000000; font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .mini-flow .flow-arrow { color: var(--green); }
.mbwp.mbwp .services { margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .service { grid-template-columns: 9rem minmax(0,1fr); gap: .75rem 2rem; background: transparent; padding: 2rem 0; border-color: var(--line); }
.mbwp.mbwp .service .label { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .service h3 { font-size: 1.5rem; }
.mbwp.mbwp .service p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .service .fit { color: var(--muted); font-size: var(--mb-small); }
.mbwp.mbwp .fit b { color: #000000; font-weight: 600; }
.mbwp.mbwp .delivery { border-color: var(--line); white-space: normal; flex-wrap: wrap; color: #000000; gap: .5rem 1rem; margin-top: .5rem; padding-top: 1rem; font-size: var(--mb-small); }
.mbwp.mbwp .delivery b { color: var(--green); font-size: var(--mb-small); font-weight: 500; }
.mbwp.mbwp .coverage { gap: .75rem; margin-top: 1.5rem; }
.mbwp.mbwp .coverage span { color: var(--muted); border-color: var(--line); border-radius: 0; padding: .5rem .75rem; font-size: var(--mb-small); }
.mbwp.mbwp .journey { grid-template-columns: repeat(3,minmax(0,1fr)); margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .journey article { padding: 1.5rem 1.5rem 0 0; }
.mbwp.mbwp .journey article + article { padding-left: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .journey .step { color: var(--green); font-size: 2rem; font-weight: 400; margin-bottom: 1rem; }
.mbwp.mbwp .journey h3 { font-size: 1.25rem; }
.mbwp.mbwp .journey p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .expert-intro { grid-template-columns: minmax(0,1fr) 170px; gap: 2rem; }
.mbwp.mbwp .expert-count { border-color: var(--line); padding-left: 1rem; }
.mbwp.mbwp .expert-count strong { color: #000000; font-size: clamp(3rem,5vw,4.5rem); font-weight: 400; }
.mbwp.mbwp .expert-count strong span { font-size: .6em; }
.mbwp.mbwp .expert-count p { font-size: var(--mb-small); color: var(--muted); letter-spacing: .05em; margin-top: .75rem; }
.mbwp.mbwp .expert-credentials { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 0 2rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .expert-credentials article { padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .expert-credentials article > span { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .expert-credentials h3 { font-size: 1.25rem; margin: .75rem 0; }
.mbwp.mbwp .expert-credentials p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .expert-baseline { color: var(--muted); font-size: var(--mb-small); line-height: 1.8; margin-top: .5rem; }
.mbwp.mbwp .expert-coverage { margin-top: 2rem; padding-top: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .expert-coverage h3 { font-size: 1.5rem; }
.mbwp.mbwp .expert-coverage ul { grid-template-columns: repeat(2,minmax(0,1fr)); gap: .75rem 2rem; margin-top: 1.5rem; }
.mbwp.mbwp .expert-coverage li { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; padding-left: 1rem; }
.mbwp.mbwp .expert-coverage li::before { top: .75em; background: var(--green); }
.mbwp.mbwp .contact { background: var(--panel); padding-block: var(--mb-space-50); border-top: 1px solid var(--line); }
.mbwp.mbwp .contact::after { background: none; }
.mbwp.mbwp .contact .kicker { font-size: var(--mb-small); color: var(--green); margin-bottom: 1.5rem; }
.mbwp.mbwp .contact h2 { font-size: clamp(1.75rem,3.5vw,3.25rem); margin-bottom: 1.5rem; }
.mbwp.mbwp .contact p { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp a.button { display: inline-flex; max-width: 100%; gap: 2rem; border: 1px solid transparent; border-radius: 0; background: var(--lime); color: #000000; font-size: var(--mb-body); font-weight: 500; padding: .85rem 1.5rem; text-decoration: none; }
.mbwp.mbwp a.button:hover, .mbwp.mbwp a.button:focus-visible { background: #000000; color: #e8eaed; }
.mbwp.mbwp a.button:active { background: var(--green); color: #e8eaed; }
.mbwp.mbwp .contact-info { color: var(--muted); font-size: var(--mb-small); gap: .75rem 2rem; margin-top: 1.5rem; }
.mbwp.mbwp .project-links { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 2rem; margin-top: 2rem; padding-top: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .project-links a { gap: .5rem; text-decoration: none; }
.mbwp.mbwp .project-links b { color: var(--green); font-size: var(--mb-body); font-weight: 500; text-decoration: underline; text-underline-offset: .2em; }
.mbwp.mbwp .project-links a > span { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; overflow-wrap: anywhere; }
.mbwp.mbwp .project-links a:hover b { color: #000000; text-decoration: none; }
.mbwp.mbwp .footer { background: #e8eaed; color: var(--muted); border-color: var(--line); padding-block: 1.5rem; font-size: .75rem; letter-spacing: .025em; line-height: 1.7; flex-wrap: wrap; }
.mbwp.mbwp .lang-link { color: var(--green); text-decoration: underline; text-decoration-color: currentColor; }
/* Viewport fallback; container rules also handle narrow WordPress content columns. */
@media (max-width: 100%) {
  .mbwp.mbwp .facts { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .mbwp.mbwp .fact:nth-child(3) { border-left: 0; padding-left: 0; }
  .mbwp.mbwp .fact:nth-child(n+3) { border-top: 1px solid var(--line); padding-top: 1.5rem; }
  .mbwp.mbwp .capabilities article { grid-template-columns: 3rem minmax(0,1fr); gap: .5rem 1rem; }
  .mbwp.mbwp .capabilities article > span { grid-row: 1 / span 2; }
  .mbwp.mbwp .capabilities p { grid-column: 2; }
  .mbwp.mbwp .evidence, .mbwp.mbwp .methods { grid-template-columns: 1fr; gap: 2rem; }
  .mbwp.mbwp .finding { border-left: 0; border-top: 1px solid var(--line); padding: 1.5rem 0 0; }
  .mbwp.mbwp .journey { grid-template-columns: 1fr; }
  .mbwp.mbwp .journey article, .mbwp.mbwp .journey article + article { border-left: 0; border-bottom: 1px solid var(--line); padding: 1.5rem 0; }
}
@media (max-width: 600px) {
  .mbwp.mbwp .hero-art { right: -230px; top: 60px; }
  .mbwp.mbwp .task-types, .mbwp.mbwp .expert-credentials, .mbwp.mbwp .expert-coverage ul, .mbwp.mbwp .project-links { grid-template-columns: 1fr; }
  .mbwp.mbwp .service { grid-template-columns: minmax(0,1fr); gap: .75rem; }
  .mbwp.mbwp .service .label, .mbwp.mbwp .service h3, .mbwp.mbwp .service > p, .mbwp.mbwp .service .delivery { grid-column: 1; grid-row: auto; }
  .mbwp.mbwp .expert-intro { grid-template-columns: minmax(0,1fr); gap: 1.5rem; }
  .mbwp.mbwp .expert-count { text-align: left; border-left: 0; padding-left: 0; }
  .mbwp.mbwp .contact-info { flex-direction: column; }
}
@container movebench (max-width: 800px) {
  .mbwp.mbwp .facts { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .mbwp.mbwp .fact:nth-child(3) { border-left: 0; padding-left: 0; }
  .mbwp.mbwp .fact:nth-child(n+3) { border-top: 1px solid var(--line); padding-top: 1.5rem; }
  .mbwp.mbwp .capabilities article { grid-template-columns: 3rem minmax(0,1fr); gap: .5rem 1rem; }
  .mbwp.mbwp .capabilities article > span { grid-row: 1 / span 2; }
  .mbwp.mbwp .capabilities p { grid-column: 2; }
  .mbwp.mbwp .evidence, .mbwp.mbwp .methods, .mbwp.mbwp .journey { grid-template-columns: 1fr; }
  .mbwp.mbwp .finding { border-left: 0; border-top: 1px solid var(--line); padding: 1.5rem 0 0; }
  .mbwp.mbwp .journey article, .mbwp.mbwp .journey article + article { border-left: 0; border-bottom: 1px solid var(--line); padding: 1.5rem 0; }
}
@container movebench (max-width: 600px) {
  .mbwp.mbwp .task-types, .mbwp.mbwp .expert-credentials, .mbwp.mbwp .expert-coverage ul, .mbwp.mbwp .project-links, .mbwp.mbwp .expert-intro { grid-template-columns: 1fr; }
  .mbwp.mbwp .service { grid-template-columns: minmax(0,1fr); }
  .mbwp.mbwp .service .label, .mbwp.mbwp .service h3, .mbwp.mbwp .service > p, .mbwp.mbwp .service .delivery { grid-column: 1; grid-row: auto; }
  .mbwp.mbwp .expert-count { text-align: left; border-left: 0; padding-left: 0; }
}
@media print {
  .mbwp.mbwp { width: 100%; max-width: none; background: #e8eaed; color: #000000; }
  .mbwp.mbwp .hero, .mbwp.mbwp .section, .mbwp.mbwp .contact { break-inside: auto; }
  .mbwp.mbwp :is(.service,.capabilities article,.expert-credentials article,.chart,.pyramid) { break-inside: avoid; }
  .mbwp.mbwp a.button { display: inline-flex; }
  .mbwp.mbwp .hero-art { opacity: .08; }
}
</style>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "#movebench",
      "name": "MOVEBENCH",
      "description": "MOVEBENCH 源自 Keep 十余年的运动健康内容实践，为运动健康 AI 提供科学的评测基准与数据。以真实场景识别模型的能力短板，以专业标准支持模型迭代，帮助模型团队持续提升运动健康专业能力与实践指导能力。",
      "email": "benchmarkcontact@keep.com",
      "parentOrganization": {
        "@type": "Organization",
        "name": "Keep"
      },
      "sameAs": [
        "https://huggingface.co/datasets/KeepaceAI/MoveBench",
        "https://github.com/Keep-Tech/MoveBench"
      ]
    },
    {
      "@type": "WebPage",
      "@id": "#webpage",
      "name": "MOVEBENCH｜让运动健康 AI 的能力可衡量、可比较、可改进",
      "description": "MOVEBENCH 源自 Keep 十余年的运动健康内容实践，为运动健康 AI 提供科学的评测基准与数据。以真实场景识别模型的能力短板，以专业标准支持模型迭代，帮助模型团队持续提升运动健康专业能力与实践指导能力。",
      "inLanguage": "zh-CN",
      "about": {
        "@id": "#movebench"
      },
      "publisher": {
        "@id": "#movebench"
      },
      "hasPart": [
        {
          "@type": "WebPageElement",
          "name": "面向模型的运动健康 AI 评测"
        },
        {
          "@type": "WebPageElement",
          "name": "SPE 三层评测架构：安全 Safety · 专业 Professional · 体验 Experience"
        },
        {
          "@type": "WebPageElement",
          "name": "资深专家团 100+ 位资深专家"
        }
      ]
    }
  ]
}
</script>
<!-- MOVEBENCH 模型厂商合作宣传册 · WordPress 嵌入片段（语义化 + AI 可识别版） -->
<!-- 使用：整段复制，粘贴到 WordPress 页面/文章的「自定义 HTML」区块。内容居中，最大宽度 1080px。 -->
<style>
.mbwp{--bg:#000000;--panel:#1a1b1d;--line:#303134;--text:#e8eaed;--muted:#bdc1c6;--lime:#00d084;--green:#00d084;--orange:#f2754f}
.mbwp,.mbwp *{box-sizing:border-box}
.mbwp{margin:0;background:#000000;color:var(--text);font-family:var(--mb-font);-webkit-font-smoothing:antialiased}
.mbwp a{color:inherit}
.mbwp button{font:inherit}
.mbwp .book{max-width:100%;margin:0 auto 40px;background:var(--bg);overflow:hidden;box-shadow:none}
.mbwp .hero{position:relative;padding:38px 68px 45px;background:#000000;isolation:isolate;overflow:hidden}
.mbwp .identity{display:flex;align-items:center;gap:12px}
.mbwp .identity img{width:42px;height:42px}
.mbwp .wordmark{font-size:var(--mb-fs-h2);letter-spacing:-1px;font-weight:500}
.mbwp .brandline{margin-left:auto;font-size:13px;letter-spacing:1.5px;color:#9aa0a6}
.mbwp .kicker{color:var(--lime);font-size:13px;letter-spacing:2px;margin:50px 0 22px}
.mbwp .hero h1{font-size:var(--mb-fs-display);font-weight:650;line-height:1.25;letter-spacing:-1.8px;margin:0}
.mbwp .hero h1 span{color:var(--lime)}
.mbwp .hero .description{font-size:15px;line-height:1.9;color:#bdc1c6;max-width:620px;margin:24px 0}
.mbwp .hero .definition{font-size:17px;line-height:1.7;margin:21px 0 0;color:#e8eaed}
.mbwp .hero-art{position:absolute;right:-98px;top:100px;width:410px;height:410px;z-index:-1;opacity:.36}
.mbwp .hero-actions{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-top:27px}
.mbwp .button{display:inline-flex;align-items:center;gap:30px;text-decoration:none;background:var(--lime);color:#0f0f0f;font-weight:650;font-size:13px;padding:13px 20px;border-radius:var(--mb-r-control)}
.mbwp .hero-actions small{color:#9aa0a6;font-size:13px}
.mbwp .hero:after{content:"";position:absolute;height:4px;bottom:0;left:0;right:0;background:linear-gradient(90deg,var(--green),var(--lime),var(--orange))}
.mbwp .facts{display:grid;grid-template-columns:repeat(3,1fr);padding:28px 68px;border-bottom:1px solid var(--line);gap:26px}
.mbwp .fact+.fact{border-left:1px solid var(--line);padding-left:28px}
.mbwp .fact strong{font-size:var(--mb-fs-h2);font-weight:500;letter-spacing:-1px;color:var(--lime)}
.mbwp .fact span{font-size:13px;margin-left:9px}
.mbwp .fact p{font-size:13px;color:var(--muted);margin:5px 0 0}
.mbwp .content{padding:0 68px}
.mbwp .section{padding:40px 0;border-bottom:1px solid var(--line)}
.mbwp .section-top{display:flex;align-items:center;gap:12px;margin-bottom:22px}
.mbwp .number{color:var(--lime);font-size:13px;letter-spacing:1px}
.mbwp .section-top small{font-size:13px;letter-spacing:2px;color:#9aa0a6}
.mbwp h2{font-size:var(--mb-fs-h2);line-height:1.5;margin:0 0 15px;letter-spacing:-.5px}
.mbwp h3{font-size:17px;line-height:1.6;margin:0 0 8px}
.mbwp p{margin:0}
.mbwp .muted{color:var(--muted);font-size:13px;line-height:1.9}
.mbwp .three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:24px}
.mbwp .problem{padding-top:18px;border-top:1px solid #5f6368}
.mbwp .problem .tag{font-size:13px;color:#00d084;margin-bottom:10px}
.mbwp .problem p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .case{margin-top:25px;padding:20px 24px;background:#1a1b1d;border-left:3px solid var(--lime)}
.mbwp .case p{font-size:13px;line-height:1.9;color:#bdc1c6}
.mbwp .case strong{color:#e8eaed}
.mbwp .case small{display:block;margin-bottom:9px;font-size:13px;letter-spacing:1px;color:#9aa0a6}
.mbwp .evidence{display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:center;margin-top:24px}
.mbwp .chart{background:#1a1b1d;border:1px solid #303134;padding:24px}
.mbwp .chart-title{font-size:13px;color:#bdc1c6;margin-bottom:20px}
.mbwp .bar-row{display:grid;grid-template-columns:75px 1fr 38px;align-items:center;gap:12px;margin:17px 0;font-size:13px}
.mbwp .track{height:10px;background:#303134;border-radius:var(--mb-r-control);overflow:hidden}
.mbwp .fill{height:100%;background:#00d084}
.mbwp .fill.highlight{background:var(--lime)}
.mbwp .bar-row b{font-size:13px;font-weight:500;text-align:right}
.mbwp .finding strong{display:block;color:var(--lime);font-size:var(--mb-fs-h1);letter-spacing:-1px;font-weight:500;line-height:1.2}
.mbwp .finding h3{font-size:19px;margin-top:12px}
.mbwp .finding p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .source{font-size:13px;line-height:1.8;color:#9aa0a6;margin-top:14px}
.mbwp .methods{display:grid;grid-template-columns:280px 1fr;gap:35px;align-items:center;margin-top:25px}
.mbwp .pyramid{display:flex;flex-direction:column;align-items:center;gap:6px}
.mbwp .tier{padding:17px 8px;text-align:center;border:1px solid #5f6368;font-size:15px}
.mbwp .tier small{display:block;font-size:13px;margin-top:4px;letter-spacing:.4px}
.mbwp .tier.top{width:58%;color:#bdc1c6;background:#1a1b1d;clip-path:polygon(18% 0,82% 0,100% 100%,0 100%)}
.mbwp .tier.middle{width:79%;background:#303134;color:#e8eaed;clip-path:polygon(13% 0,87% 0,100% 100%,0 100%)}
.mbwp .tier.base{width:100%;background:var(--lime);color:#0f0f0f;clip-path:polygon(10% 0,90% 0,100% 100%,0 100%)}
.mbwp .method-list{display:grid;gap:18px}
.mbwp .method-list h3{font-size:15px;margin-bottom:4px}
.mbwp .method-list p{font-size:13px;line-height:1.85;color:var(--muted)}
.mbwp .mini-flow{display:flex;gap:12px;flex-wrap:wrap;align-items:center;padding:17px 20px;margin-top:24px;background:#1a1b1d;color:#bdc1c6;font-size:13px}
.mbwp .mini-flow .flow-arrow{color:#9aa0a6}
.mbwp .services{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px}
.mbwp .service{border:1px solid #303134;padding:23px;background:#0f0f0f}
.mbwp .service .label{color:#00d084;font-size:13px;letter-spacing:1px;margin-bottom:12px}
.mbwp .service h3{font-size:19px}
.mbwp .service p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .delivery{border-top:1px solid #303134;margin-top:17px;padding-top:13px;font-size:13px;line-height:1.9;color:#bdc1c6}
.mbwp .delivery b{display:block;color:#00d084;font-size:13px;margin-bottom:4px;font-weight:500}
.mbwp .coverage{display:flex;gap:9px;flex-wrap:wrap;margin-top:20px}
.mbwp .coverage span{border:1px solid #303134;border-radius:var(--mb-r-control);padding:7px 11px;font-size:13px;color:#bdc1c6}
.mbwp .journey{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:25px}
.mbwp .journey .step{font-size:var(--mb-fs-h2);color:#9aa0a6;font-weight:500;margin-bottom:11px}
.mbwp .journey h3{font-size:17px}
.mbwp .journey p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .contact{position:relative;isolation:isolate;overflow:hidden;background:#000000;padding:40px 68px 46px}
.mbwp .contact:after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse at 0% 140%,#00d084 0%,transparent 50%),radial-gradient(ellipse at 55% 155%,#00d084 0%,transparent 60%),radial-gradient(ellipse at 110% 145%,#5f6368 0%,transparent 55%);opacity:.6}
.mbwp .contact .kicker{margin:0 0 17px}
.mbwp .contact h2{font-size:var(--mb-fs-h2)}
.mbwp .contact p{font-size:13px;color:#bdc1c6;line-height:1.9;max-width:720px}
.mbwp .contact-info{display:flex;flex-wrap:wrap;gap:12px 26px;margin-top:24px;font-size:13px;color:#bdc1c6}
.mbwp .contact-info a{text-underline-offset:4px}
.mbwp .footer{display:flex;justify-content:space-between;gap:20px;padding:20px 68px;border-top:1px solid #303134;background:#000000;color:#9aa0a6;font-size:13px;letter-spacing:.5px}
.mbwp a:focus-visible,.mbwp button:focus-visible{outline:2px solid var(--green);outline-offset:5px}
@media(max-width:680px){.mbwp .book{margin-bottom:0}
.mbwp .hero{padding:26px 24px 34px}
.mbwp .identity img{width:34px;height:34px}
.mbwp .wordmark{font-size:var(--mb-fs-h3)}
.mbwp .brandline{font-size:13px;letter-spacing:.4px}
.mbwp .kicker{margin-top:38px;font-size:13px;letter-spacing:1px}
.mbwp .hero h1{font-size:var(--mb-fs-h1);letter-spacing:-1px}
.mbwp .hero .definition{font-size:15px}
.mbwp .hero .description{font-size:13px}
.mbwp .hero-art{right:-235px;top:130px}
.mbwp .facts{padding:24px;gap:10px}
.mbwp .fact+.fact{padding-left:12px}
.mbwp .fact strong{font-size:var(--mb-fs-h2)}
.mbwp .fact span{display:block;margin:2px 0 0;font-size:13px}
.mbwp .fact p{font-size:13px;line-height:1.7}
.mbwp .content{padding:0 24px}
.mbwp .section{padding:30px 0}
.mbwp h2{font-size:var(--mb-fs-h3)}
.mbwp .three,.mbwp .evidence,.mbwp .methods,.mbwp .services,.mbwp .journey{grid-template-columns:1fr;gap:22px}
.mbwp .three{gap:18px}
.mbwp .problem{padding-top:14px}
.mbwp .pyramid{max-width:300px;width:100%;margin:0 auto}
.mbwp .chart{padding:20px 16px}
.mbwp .bar-row{grid-template-columns:70px 1fr 34px;gap:8px}
.mbwp .finding strong{font-size:var(--mb-fs-h1)}
.mbwp .service{padding:21px}
.mbwp .journey{gap:20px}
.mbwp .journey .step{font-size:19px;margin-bottom:5px}
.mbwp .contact{padding:32px 24px 38px}
.mbwp .contact h2{font-size:var(--mb-fs-h2)}
.mbwp .contact-info{flex-direction:column;font-size:13px}
.mbwp .contact-info a{overflow-wrap:anywhere}
.mbwp .footer{padding:20px 24px;flex-wrap:wrap;font-size:13px}
.mbwp .source{font-size:13px}}
@media print{@page{size:A4;margin:12mm}
.mbwp{background:#0f0f0f;print-color-adjust:exact;-webkit-print-color-adjust:exact}
.mbwp .book{margin:0;box-shadow:none;max-width:none}
.mbwp .hero,.mbwp .section,.mbwp .facts,.mbwp .contact,.mbwp .service{break-inside:avoid}
.mbwp .hero{padding:30px 35px}
.mbwp .hero h1{font-size:var(--mb-fs-h1)}
.mbwp .content{padding:0 35px}
.mbwp .facts,.mbwp .contact,.mbwp .footer{padding-left:35px;padding-right:35px}
.mbwp .section{padding-top:27px;padding-bottom:27px}
.mbwp .button{display:none}
.mbwp .source{color:#bdc1c6}}
.mbwp .hero h1{font-size:var(--mb-fs-h1);letter-spacing:-1.4px}
.mbwp .hero .description{max-width:710px}
.mbwp .hero .definition{font-size:17px}
.mbwp .hero-actions small{line-height:1.8}
.mbwp .capabilities{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:26px}
.mbwp .capabilities article{border-top:1px solid #5f6368;padding-top:18px}
.mbwp .capabilities article>span{font-size:13px;color:#00d084;letter-spacing:2px}
.mbwp .capabilities h3{font-size:17px;margin:10px 0 8px}
.mbwp .capabilities p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .scope{background:#1a1b1d;border-left:3px solid var(--lime);padding:21px 24px;margin-top:27px}
.mbwp .scope h3{font-size:17px;color:#e8eaed}
.mbwp .scope p{font-size:13px;line-height:2;color:#bdc1c6}
.mbwp .scope small{display:block;margin-top:10px;color:#9aa0a6;font-size:13px;line-height:1.8}
.mbwp .service .fit{font-size:13px;line-height:1.8;color:#9aa0a6;margin-bottom:12px}
.mbwp .fit b{font-weight:500;margin-right:8px;color:#bdc1c6}
@media(max-width:680px){.mbwp .hero h1{font-size:var(--mb-fs-h1);letter-spacing:-.8px}
.mbwp .hero .definition{font-size:13px}
.mbwp .capabilities{grid-template-columns:1fr;gap:19px}
.mbwp .scope{padding:18px}
.mbwp .contact h2{font-size:var(--mb-fs-h3)}}
@media print{.mbwp .hero h1{font-size:var(--mb-fs-h2)}
.mbwp .capabilities{gap:18px}
.mbwp .scope{break-inside:avoid}}
.mbwp .fact .text-stat{font-size:var(--mb-fs-h2);letter-spacing:0}
.mbwp .facts{align-items:center}
.mbwp .facts .fact{min-width:0}
.mbwp .capabilities{grid-template-columns:1fr;gap:0;border-top:1px solid #5f6368;margin-top:24px}
.mbwp .capabilities article{display:grid;grid-template-columns:62px 220px minmax(0,1fr);align-items:start;gap:18px;border-top:0;border-bottom:1px solid #303134;padding:18px 0}
.mbwp .capabilities article>span{padding-top:3px}
.mbwp .capabilities h3{margin:0;font-size:15px}
.mbwp .capabilities p{margin:0;font-size:13px;line-height:1.8}
.mbwp .services{display:block;border-top:1px solid #5f6368;margin-top:26px}
.mbwp .service{display:grid;grid-template-columns:135px minmax(0,1fr);gap:10px 22px;border:0;border-bottom:1px solid #303134;background:transparent;padding:24px 0}
.mbwp .service .label{grid-column:1;grid-row:1 / span 4;padding-top:5px;margin:0;font-size:13px;letter-spacing:.5px}
.mbwp .service h3,.mbwp .service>p,.mbwp .service .delivery{grid-column:2}
.mbwp .service h3{margin:0;font-size:19px}
.mbwp .service .fit{margin:0;font-size:13px}
.mbwp .service>p{margin:0}
.mbwp .delivery{margin:3px 0 0;padding:10px 0 0;border-top:1px solid #303134;display:flex;align-items:baseline;gap:14px;font-size:13px;line-height:1.8;white-space:nowrap}
.mbwp .delivery b{display:inline;margin:0;flex-shrink:0;font-size:13px}
.mbwp .delivery span{min-width:0}
.mbwp .chart{border:0;border-top:1px solid #5f6368;border-bottom:1px solid #303134;background:transparent;padding:22px 0}
.mbwp .bar-row{padding:8px 0;margin:5px 0}
.mbwp .finding{border-left:1px solid #303134;padding-left:25px}
.mbwp .finding-label{font-size:13px;color:#9aa0a6;letter-spacing:.5px}
.mbwp .finding h3{margin-top:14px;font-size:var(--mb-fs-h3)}
.mbwp .method-list{gap:0}
.mbwp .method-list>div{padding:15px 0;border-bottom:1px solid #303134}
.mbwp .method-list>div:first-child{padding-top:0}
.mbwp .method-list>div:last-child{border-bottom:0}
.mbwp .journey{gap:0;border-top:1px solid #5f6368}
.mbwp .journey article{padding:20px 22px 0 0}
.mbwp .journey article+article{border-left:1px solid #303134;padding-left:22px}
@media(max-width:680px){.mbwp .fact .text-stat{font-size:19px}
.mbwp .capabilities article{grid-template-columns:43px minmax(0,1fr);gap:6px 12px;padding:17px 0}
.mbwp .capabilities article>span{grid-row:1 / span 2}
.mbwp .capabilities p{grid-column:2}
.mbwp .service{grid-template-columns:1fr;gap:9px;padding:22px 0}
.mbwp .service .label{grid-column:1;grid-row:auto;padding:0}
.mbwp .service h3,.mbwp .service>p,.mbwp .service .delivery{grid-column:1}
.mbwp .delivery{white-space:normal;gap:8px;flex-wrap:wrap}
.mbwp .delivery span{line-height:1.9}
.mbwp .finding{border-left:0;border-top:1px solid #303134;padding:22px 0 0}
.mbwp .journey article,.mbwp .journey article+article{border-left:0;border-bottom:1px solid #303134;padding:18px 0}
.mbwp .journey article:last-child{border-bottom:0}}
@media print{.mbwp .service{break-inside:avoid}
.mbwp .delivery{white-space:normal}
.mbwp .capabilities article{break-inside:avoid}}
.mbwp .facts{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;align-items:start}
.mbwp .fact+.fact{padding-left:18px}
.mbwp .fact span{display:block;margin:4px 0 0}
.mbwp .fact p{line-height:1.8}
.mbwp .fact .text-stat{font-size:var(--mb-fs-h2);line-height:1.8}
.mbwp .project-links{display:grid;grid-template-columns:1.2fr 1fr;gap:24px;margin-top:26px;padding-top:20px;border-top:1px solid #303134}
.mbwp .project-links a{text-decoration:none;display:flex;flex-direction:column;gap:7px;min-width:0}
.mbwp .project-links b{color:#bdc1c6;font-size:13px;font-weight:500}
.mbwp .project-links b span{margin-left:9px}
.mbwp .project-links a>span{color:#bdc1c6;font-size:13px;overflow-wrap:anywhere;line-height:1.8}
.mbwp .project-links a:hover b{color:#e8eaed}
@media(max-width:680px){.mbwp .facts{grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 16px}
.mbwp .fact+.fact{padding-left:16px}
.mbwp .fact:nth-child(3){padding-left:0;border-left:0}
.mbwp .fact .text-stat{font-size:var(--mb-fs-h3);line-height:1.5}
.mbwp .project-links{grid-template-columns:1fr;gap:19px}}
.mbwp .task-types{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px;margin:18px 0;padding:0;list-style:none;counter-reset:task}
.mbwp .task-types li{counter-increment:task;display:flex;gap:12px;font-size:13px;line-height:1.8;color:#bdc1c6;padding-bottom:8px;border-bottom:1px solid #303134}
.mbwp .task-types li:before{content:counter(task,decimal-leading-zero);color:#9aa0a6;font-size:13px;min-width:18px;padding-top:2px}
.mbwp .spe-summary{font-size:15px;color:#bdc1c6;line-height:1.8;margin:0 0 14px}
.mbwp .spe-letter{display:inline-block;margin-right:9px;font-weight:650}
.mbwp .tier{padding-top:14px;padding-bottom:14px}
@media(max-width:680px){.mbwp .task-types{grid-template-columns:1fr;gap:8px}
.mbwp .spe-summary{font-size:13px}}
.mbwp .expert-intro{display:grid;grid-template-columns:minmax(0,1fr) 170px;gap:35px;align-items:center}
.mbwp .expert-intro .muted{max-width:620px}
.mbwp .expert-count{text-align:right;border-left:1px solid #303134}
.mbwp .expert-count strong{font-size:var(--mb-fs-display);line-height:1.1;color:var(--lime);font-weight:500;letter-spacing:-2px}
.mbwp .expert-count strong span{font-size:var(--mb-fs-h2);vertical-align:top;line-height:1.4}
.mbwp .expert-count p{font-size:13px;letter-spacing:3px;color:#bdc1c6;margin-top:10px}
.mbwp .expert-credentials{display:grid;grid-template-columns:1fr 1fr;gap:0 28px;margin-top:28px}
.mbwp .expert-credentials article{border-top:1px solid #303134;padding:19px 0}
.mbwp .expert-credentials article>span{font-size:13px;letter-spacing:1px;color:#00d084}
.mbwp .expert-credentials h3{font-size:17px;margin:9px 0}
.mbwp .expert-credentials p{font-size:13px;line-height:1.9;color:var(--muted)}
.mbwp .expert-baseline{font-size:13px;line-height:1.9;color:#9aa0a6;margin-top:4px}
.mbwp .expert-coverage{margin-top:25px;padding-top:23px;border-top:1px solid #303134}
.mbwp .expert-coverage h3{font-size:17px}
.mbwp .expert-coverage ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:9px 28px;padding:0;margin:16px 0 0}
.mbwp .expert-coverage li{font-size:13px;line-height:1.8;color:#bdc1c6;padding-left:13px;position:relative}
.mbwp .expert-coverage li:before{content:"";position:absolute;width:4px;height:4px;left:0;top:9px;background:#00d084}
.mbwp .expert-value{margin-top:25px;gap:10px 15px}
@media(max-width:680px){.mbwp .expert-intro{grid-template-columns:minmax(0,1fr) 94px;gap:16px}
.mbwp .expert-count strong{font-size:var(--mb-fs-h1);letter-spacing:-1px}
.mbwp .expert-count strong span{font-size:var(--mb-fs-h3)}
.mbwp .expert-count p{font-size:13px;letter-spacing:1px}
.mbwp .expert-credentials,.mbwp .expert-coverage ul{grid-template-columns:1fr}
.mbwp .expert-credentials{margin-top:24px}
.mbwp .expert-value{font-size:13px}}
@media print{.mbwp .expert-credentials article,.mbwp .expert-coverage{break-inside:avoid}}
.mbwp .lang-link{color:inherit;text-decoration:underline;text-decoration-color:#9aa0a6;text-underline-offset:3px}
.mbwp .lang-link:hover{color:var(--lime);text-decoration-color:var(--lime)}

/* ===== WordPress 嵌入适配 ===== */
.mbwp,.mbwp *{box-sizing:border-box}
.mbwp{
  width:100vw;max-width:100%;margin-left:50%;transform:translateX(-50%);
  background:#0f0f0f;color:var(--text);
  font-family:var(--mb-font);
  -webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent;
  position:relative;
}
.mbwp h1,.mbwp h2,.mbwp h3,.mbwp h4,.mbwp p,.mbwp ol,.mbwp ul,.mbwp figure{margin:0}
.mbwp ol,.mbwp ul{padding:0}
.mbwp a{text-decoration:none;color:inherit}
.mbwp button{font:inherit}
.mbwp a:focus-visible,.mbwp button:focus-visible{outline:2px solid #00d084;outline-offset:4px}
.mbwp .book{max-width:none;width:100%;margin:0;box-shadow:none}
@media(max-width:100%){
  .mbwp .hero{padding:34px 36px 40px}
  .mbwp .facts{padding:24px 36px}
  .mbwp .content{padding:0 36px}
  .mbwp .contact{padding:34px 36px 38px}
  .mbwp .footer{padding:18px 36px}
  .mbwp .facts{grid-template-columns:repeat(2,minmax(0,1fr))}
  .mbwp .fact:nth-child(3){padding-left:0;border-left:0}
  .mbwp .fact:nth-child(n+3){border-top:1px solid var(--line);padding-top:14px}
  .mbwp .expert-intro{grid-template-columns:minmax(0,1fr) 130px}
  .mbwp .expert-count strong{font-size:var(--mb-fs-h1)}
  .mbwp .methods{grid-template-columns:220px 1fr;gap:22px}
}
@media(max-width:640px){
  .mbwp .hero{padding:26px 22px 34px}
  .mbwp .facts{padding:22px}
  .mbwp .content{padding:0 22px}
  .mbwp .contact{padding:30px 22px 36px}
  .mbwp .footer{padding:18px 22px}
}
</style>
<style id="movebench-tt3-override">
/* MoveBench / Twenty Twenty-Three default style adaptation.
 * Load AFTER the original embed CSS. Scoped to .mbwp only.
 * No content, links, chart values, or structured data changes.
 */
.mbwp.mbwp {
  --bg: #000000;
  --panel: #e8eaed;
  --line: #e8eaed;
  --text: #000000;
  --muted: #5f6368;
  --lime: #00d084;
  --green: #303134;
  --orange: #303134;
  --mb-space-30: clamp(1.5rem, 5vw, 2rem);
  --mb-space-40: clamp(1.8rem, 1.8rem + ((1vw - .48rem) * 2.885), 3rem);
  --mb-space-50: clamp(2.5rem, 8vw, 4.5rem);
  --mb-small: clamp(.875rem, .83rem + .2vw, 1rem);
  --mb-body: clamp(1rem, .95rem + .2vw, 1.125rem);
  width: 100%; max-width: 100%; min-width: 0;
  margin: 0 auto; transform: none;
  background: var(--bg); color: var(--text);
  font-family: var(--mb-font);
  font-size: var(--mb-body); font-weight: 400; line-height: 1.6;
  text-align: left; overflow-wrap: break-word;
  container-name: movebench; container-type: inline-size;
}
.mbwp.mbwp *, .mbwp.mbwp *::before, .mbwp.mbwp *::after { box-sizing: border-box; }
.mbwp.mbwp .book { width: 100%; max-width: none; margin: 0; background: #e8eaed; box-shadow: none; overflow: visible; }
.mbwp.mbwp :is(h1,h2,h3,h4,p,ol,ul,figure) { margin: 0; }
.mbwp.mbwp :is(h1,h2,h3,h4) { color: #000000; font-weight: 400; letter-spacing: 0; text-wrap: pretty; }
.mbwp.mbwp h2 { font-size: clamp(1.75rem, 3.8vw, 3.25rem); line-height: 1.3; margin-bottom: 1.5rem; }
.mbwp.mbwp h3 { font-size: clamp(1.125rem, 1.7vw, 1.5rem); line-height: 1.45; margin-bottom: .75rem; }
.mbwp.mbwp p { line-height: 1.8; }
.mbwp.mbwp a { color: var(--green); text-decoration: underline; text-underline-offset: .2em; text-decoration-thickness: 1px; }
.mbwp.mbwp a:hover { color: #000000; text-decoration: none; }
.mbwp.mbwp a:active { color: var(--green); }
.mbwp.mbwp :is(a,button):focus-visible { outline: 2px dashed var(--green); outline-offset: 5px; text-decoration: underline dashed; }
.mbwp.mbwp :is(.hero,.facts,.contact,.footer) { padding-inline: var(--mb-space-30); }
.mbwp.mbwp .content { padding: 0 var(--mb-space-30); }
.mbwp.mbwp .hero { padding-block: var(--mb-space-50); background: #e8eaed; border-bottom: 1px solid var(--line); isolation: isolate; }
.mbwp.mbwp .hero::after { height: 3px; background: var(--lime); }
.mbwp.mbwp .hero-art { right: -130px; top: 45px; width: 400px; height: 400px; opacity: .12; }
.mbwp.mbwp .hero-art g[stroke] { stroke: var(--green); }
.mbwp.mbwp .hero-art g[fill] { fill: var(--green); }
.mbwp.mbwp .hero-art path[fill] { fill: var(--green); }
.mbwp.mbwp .kicker { color: var(--green); font-size: var(--mb-small); letter-spacing: .06em; margin: 0 0 1.5rem; }
.mbwp.mbwp .hero .definition { max-width: 100%; color: #000000; font-size: clamp(1.875rem, 4.4vw, 3.625rem); font-weight: 400; line-height: 1.3; margin: 0; text-wrap: pretty; }
.mbwp.mbwp .hero .description { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; margin: 1.5rem 0 0; }
.mbwp.mbwp .hero-actions { gap: 1.5rem; margin-top: 1.5rem; }
.mbwp.mbwp .hero-actions small { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .facts { grid-template-columns: repeat(4,minmax(0,1fr)); gap: 1.5rem; padding-block: var(--mb-space-40); border-color: var(--line); align-items: start; }
.mbwp.mbwp .fact + .fact { padding-left: 1.5rem; border-left: 1px solid var(--line); }
.mbwp.mbwp .fact strong { color: #000000; font-size: clamp(2.25rem, 4vw, 3.625rem); font-weight: 400; line-height: 1.2; letter-spacing: -.025em; font-variant-numeric: tabular-nums; }
.mbwp.mbwp .fact span { display: block; color: #000000; font-size: var(--mb-body); margin: .75rem 0 0; }
.mbwp.mbwp .fact p { font-size: var(--mb-small); color: var(--muted); margin-top: .5rem; line-height: 1.7; }
.mbwp.mbwp .section { padding-block: var(--mb-space-50); border-color: var(--line); scroll-margin-top: 2rem; }
.mbwp.mbwp .section-top { margin-bottom: 1.5rem; gap: .75rem; align-items: baseline; }
.mbwp.mbwp .number { font-size: var(--mb-small); color: var(--green); letter-spacing: .02em; }
.mbwp.mbwp .section-top small { color: var(--muted); font-size: .75rem; line-height: 1.6; letter-spacing: .1em; }
.mbwp.mbwp .muted { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .capabilities { margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .capabilities article { grid-template-columns: 4rem minmax(10rem, .8fr) minmax(0,1.4fr); gap: 1.5rem; padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .capabilities article > span { color: var(--green); font-size: var(--mb-small); letter-spacing: .03em; padding-top: .2rem; }
.mbwp.mbwp .capabilities h3 { font-size: 1.25rem; margin: 0; }
.mbwp.mbwp .capabilities p { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; }
.mbwp.mbwp .scope { background: var(--panel); border-left: 1px solid var(--green); margin-top: var(--mb-space-40); padding: var(--mb-space-30); }
.mbwp.mbwp .scope h3 { color: #000000; font-size: 1.5rem; }
.mbwp.mbwp .task-types { grid-template-columns: repeat(2,minmax(0,1fr)); gap: .75rem 2rem; margin: 1.5rem 0; }
.mbwp.mbwp .task-types li { color: #000000; font-size: var(--mb-body); border-color: var(--line); line-height: 1.7; padding-bottom: .75rem; gap: .75rem; }
.mbwp.mbwp .task-types li::before { color: var(--green); font-size: var(--mb-small); min-width: 1.5rem; }
.mbwp.mbwp .scope small { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .evidence { grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 2rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .chart { background: transparent; border-color: var(--line); padding: 1.5rem 0; }
.mbwp.mbwp .chart-title { color: #000000; font-size: var(--mb-body); margin-bottom: 1.5rem; }
.mbwp.mbwp .bar-row { grid-template-columns: 5em minmax(0,1fr) 3em; font-size: var(--mb-small); gap: .75rem; padding: .5rem 0; margin: .75rem 0; }
.mbwp.mbwp .track { height: 12px; background: #e8eaed; border-radius: 0; }
.mbwp.mbwp .fill { background: #9aa0a6; }
.mbwp.mbwp .fill.highlight { background: var(--green); }
.mbwp.mbwp .bar-row b { font-size: var(--mb-small); font-weight: 500; color: #000000; font-variant-numeric: tabular-nums; }
.mbwp.mbwp .finding { border-color: var(--line); padding-left: 2rem; }
.mbwp.mbwp .finding-label { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .finding h3 { font-size: 1.5rem; margin: .75rem 0; }
.mbwp.mbwp .finding p { font-size: var(--mb-body); line-height: 1.8; color: var(--muted); }
.mbwp.mbwp .spe-summary { color: var(--green); font-size: var(--mb-body); margin-bottom: .75rem; }
.mbwp.mbwp .methods { grid-template-columns: minmax(260px,.8fr) minmax(0,1.5fr); gap: 2.5rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .pyramid { width: 100%; max-width: 360px; margin: auto; gap: .5rem; }
.mbwp.mbwp .tier { padding: 1.25rem .5rem; border-color: var(--line); font-size: 1.125rem; line-height: 1.5; }
.mbwp.mbwp .tier small { font-size: .875rem; letter-spacing: 0; margin-top: .25rem; line-height: 1.5; }
.mbwp.mbwp .tier.top { width: 68%; color: #000000; background: #e8eaed; }
.mbwp.mbwp .tier.middle { width: 84%; color: #000000; background: #e8eaed; }
.mbwp.mbwp .tier.base { width: 100%; color: #000000; background: var(--lime); }
.mbwp.mbwp .method-list > div { padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .method-list h3 { font-size: 1.25rem; margin-bottom: .5rem; }
.mbwp.mbwp .method-list p { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; }
.mbwp.mbwp .mini-flow { margin-top: var(--mb-space-40); padding: 1.25rem 1.5rem; gap: .75rem; background: var(--panel); color: #000000; font-size: var(--mb-small); line-height: 1.7; }
.mbwp.mbwp .mini-flow .flow-arrow { color: var(--green); }
.mbwp.mbwp .services { margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .service { grid-template-columns: 9rem minmax(0,1fr); gap: .75rem 2rem; background: transparent; padding: 2rem 0; border-color: var(--line); }
.mbwp.mbwp .service .label { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .service h3 { font-size: 1.5rem; }
.mbwp.mbwp .service p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .service .fit { color: var(--muted); font-size: var(--mb-small); }
.mbwp.mbwp .fit b { color: #000000; font-weight: 600; }
.mbwp.mbwp .delivery { border-color: var(--line); white-space: normal; flex-wrap: wrap; color: #000000; gap: .5rem 1rem; margin-top: .5rem; padding-top: 1rem; font-size: var(--mb-small); }
.mbwp.mbwp .delivery b { color: var(--green); font-size: var(--mb-small); font-weight: 500; }
.mbwp.mbwp .coverage { gap: .75rem; margin-top: 1.5rem; }
.mbwp.mbwp .coverage span { color: var(--muted); border-color: var(--line); border-radius: 0; padding: .5rem .75rem; font-size: var(--mb-small); }
.mbwp.mbwp .journey { grid-template-columns: repeat(3,minmax(0,1fr)); margin-top: var(--mb-space-40); border-color: var(--line); }
.mbwp.mbwp .journey article { padding: 1.5rem 1.5rem 0 0; }
.mbwp.mbwp .journey article + article { padding-left: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .journey .step { color: var(--green); font-size: 2rem; font-weight: 400; margin-bottom: 1rem; }
.mbwp.mbwp .journey h3 { font-size: 1.25rem; }
.mbwp.mbwp .journey p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .expert-intro { grid-template-columns: minmax(0,1fr) 170px; gap: 2rem; }
.mbwp.mbwp .expert-count { border-color: var(--line); padding-left: 1rem; }
.mbwp.mbwp .expert-count strong { color: #000000; font-size: clamp(3rem,5vw,4.5rem); font-weight: 400; }
.mbwp.mbwp .expert-count strong span { font-size: .6em; }
.mbwp.mbwp .expert-count p { font-size: var(--mb-small); color: var(--muted); letter-spacing: .05em; margin-top: .75rem; }
.mbwp.mbwp .expert-credentials { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 0 2rem; margin-top: var(--mb-space-40); }
.mbwp.mbwp .expert-credentials article { padding: 1.5rem 0; border-color: var(--line); }
.mbwp.mbwp .expert-credentials article > span { color: var(--green); font-size: var(--mb-small); letter-spacing: 0; }
.mbwp.mbwp .expert-credentials h3 { font-size: 1.25rem; margin: .75rem 0; }
.mbwp.mbwp .expert-credentials p { font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp .expert-baseline { color: var(--muted); font-size: var(--mb-small); line-height: 1.8; margin-top: .5rem; }
.mbwp.mbwp .expert-coverage { margin-top: 2rem; padding-top: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .expert-coverage h3 { font-size: 1.5rem; }
.mbwp.mbwp .expert-coverage ul { grid-template-columns: repeat(2,minmax(0,1fr)); gap: .75rem 2rem; margin-top: 1.5rem; }
.mbwp.mbwp .expert-coverage li { color: var(--muted); font-size: var(--mb-body); line-height: 1.8; padding-left: 1rem; }
.mbwp.mbwp .expert-coverage li::before { top: .75em; background: var(--green); }
.mbwp.mbwp .contact { background: var(--panel); padding-block: var(--mb-space-50); border-top: 1px solid var(--line); }
.mbwp.mbwp .contact::after { background: none; }
.mbwp.mbwp .contact .kicker { font-size: var(--mb-small); color: var(--green); margin-bottom: 1.5rem; }
.mbwp.mbwp .contact h2 { font-size: clamp(1.75rem,3.5vw,3.25rem); margin-bottom: 1.5rem; }
.mbwp.mbwp .contact p { max-width: 650px; font-size: var(--mb-body); color: var(--muted); line-height: 1.8; }
.mbwp.mbwp a.button { display: inline-flex; max-width: 100%; gap: 2rem; border: 1px solid transparent; border-radius: 0; background: var(--lime); color: #000000; font-size: var(--mb-body); font-weight: 500; padding: .85rem 1.5rem; text-decoration: none; }
.mbwp.mbwp a.button:hover, .mbwp.mbwp a.button:focus-visible { background: #000000; color: #e8eaed; }
.mbwp.mbwp a.button:active { background: var(--green); color: #e8eaed; }
.mbwp.mbwp .contact-info { color: var(--muted); font-size: var(--mb-small); gap: .75rem 2rem; margin-top: 1.5rem; }
.mbwp.mbwp .project-links { grid-template-columns: repeat(2,minmax(0,1fr)); gap: 2rem; margin-top: 2rem; padding-top: 1.5rem; border-color: var(--line); }
.mbwp.mbwp .project-links a { gap: .5rem; text-decoration: none; }
.mbwp.mbwp .project-links b { color: var(--green); font-size: var(--mb-body); font-weight: 500; text-decoration: underline; text-underline-offset: .2em; }
.mbwp.mbwp .project-links a > span { color: var(--muted); font-size: var(--mb-small); line-height: 1.7; overflow-wrap: anywhere; }
.mbwp.mbwp .project-links a:hover b { color: #000000; text-decoration: none; }
.mbwp.mbwp .footer { background: #e8eaed; color: var(--muted); border-color: var(--line); padding-block: 1.5rem; font-size: .75rem; letter-spacing: .025em; line-height: 1.7; flex-wrap: wrap; }
.mbwp.mbwp .lang-link { color: var(--green); text-decoration: underline; text-decoration-color: currentColor; }
/* Viewport fallback; container rules also handle narrow WordPress content columns. */
@media (max-width: 100%) {
  .mbwp.mbwp .facts { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .mbwp.mbwp .fact:nth-child(3) { border-left: 0; padding-left: 0; }
  .mbwp.mbwp .fact:nth-child(n+3) { border-top: 1px solid var(--line); padding-top: 1.5rem; }
  .mbwp.mbwp .capabilities article { grid-template-columns: 3rem minmax(0,1fr); gap: .5rem 1rem; }
  .mbwp.mbwp .capabilities article > span { grid-row: 1 / span 2; }
  .mbwp.mbwp .capabilities p { grid-column: 2; }
  .mbwp.mbwp .evidence, .mbwp.mbwp .methods { grid-template-columns: 1fr; gap: 2rem; }
  .mbwp.mbwp .finding { border-left: 0; border-top: 1px solid var(--line); padding: 1.5rem 0 0; }
  .mbwp.mbwp .journey { grid-template-columns: 1fr; }
  .mbwp.mbwp .journey article, .mbwp.mbwp .journey article + article { border-left: 0; border-bottom: 1px solid var(--line); padding: 1.5rem 0; }
}
@media (max-width: 600px) {
  .mbwp.mbwp .hero-art { right: -230px; top: 60px; }
  .mbwp.mbwp .task-types, .mbwp.mbwp .expert-credentials, .mbwp.mbwp .expert-coverage ul, .mbwp.mbwp .project-links { grid-template-columns: 1fr; }
  .mbwp.mbwp .service { grid-template-columns: minmax(0,1fr); gap: .75rem; }
  .mbwp.mbwp .service .label, .mbwp.mbwp .service h3, .mbwp.mbwp .service > p, .mbwp.mbwp .service .delivery { grid-column: 1; grid-row: auto; }
  .mbwp.mbwp .expert-intro { grid-template-columns: minmax(0,1fr); gap: 1.5rem; }
  .mbwp.mbwp .expert-count { text-align: left; border-left: 0; padding-left: 0; }
  .mbwp.mbwp .contact-info { flex-direction: column; }
}
@container movebench (max-width: 800px) {
  .mbwp.mbwp .facts { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .mbwp.mbwp .fact:nth-child(3) { border-left: 0; padding-left: 0; }
  .mbwp.mbwp .fact:nth-child(n+3) { border-top: 1px solid var(--line); padding-top: 1.5rem; }
  .mbwp.mbwp .capabilities article { grid-template-columns: 3rem minmax(0,1fr); gap: .5rem 1rem; }
  .mbwp.mbwp .capabilities article > span { grid-row: 1 / span 2; }
  .mbwp.mbwp .capabilities p { grid-column: 2; }
  .mbwp.mbwp .evidence, .mbwp.mbwp .methods, .mbwp.mbwp .journey { grid-template-columns: 1fr; }
  .mbwp.mbwp .finding { border-left: 0; border-top: 1px solid var(--line); padding: 1.5rem 0 0; }
  .mbwp.mbwp .journey article, .mbwp.mbwp .journey article + article { border-left: 0; border-bottom: 1px solid var(--line); padding: 1.5rem 0; }
}
@container movebench (max-width: 600px) {
  .mbwp.mbwp .task-types, .mbwp.mbwp .expert-credentials, .mbwp.mbwp .expert-coverage ul, .mbwp.mbwp .project-links, .mbwp.mbwp .expert-intro { grid-template-columns: 1fr; }
  .mbwp.mbwp .service { grid-template-columns: minmax(0,1fr); }
  .mbwp.mbwp .service .label, .mbwp.mbwp .service h3, .mbwp.mbwp .service > p, .mbwp.mbwp .service .delivery { grid-column: 1; grid-row: auto; }
  .mbwp.mbwp .expert-count { text-align: left; border-left: 0; padding-left: 0; }
}
@media print {
  .mbwp.mbwp { width: 100%; max-width: none; background: #e8eaed; color: #000000; }
  .mbwp.mbwp .hero, .mbwp.mbwp .section, .mbwp.mbwp .contact { break-inside: auto; }
  .mbwp.mbwp :is(.service,.capabilities article,.expert-credentials article,.chart,.pyramid) { break-inside: avoid; }
  .mbwp.mbwp a.button { display: inline-flex; }
  .mbwp.mbwp .hero-art { opacity: .08; }
}

/* MoveBench brand palette — adapted from user reference, not official sampled values. */
.mbwp.mbwp {
  --mb-ink: #000000;
  --mb-emerald: #00d084;
  --mb-yellow: #f2754f;
  --mb-coral: #f2754f;
  --mb-gradient: linear-gradient(115deg, #00d084 0%, #00d084 35%, #f2754f 55%, #f2754f 77%, #f2754f 100%);
  --panel: #e8eaed;
  --line: #e8eaed;
  --muted: #5f6368;
  --lime: #00d084;
  --green: #00d084;
  --orange: #00d084;
}
.mbwp.mbwp .hero {
  background: radial-gradient(ellipse at 12% 115%, #303134 0%, transparent 55%), var(--mb-ink);
  color: #e8eaed; border-color: #303134;
}
.mbwp.mbwp .hero::after { background: var(--mb-gradient); }
.mbwp.mbwp .hero .definition { color: #e8eaed; }
.mbwp.mbwp .hero :is(.description,.hero-actions small) { color: #bdc1c6; }
.mbwp.mbwp .hero :is(.kicker,.lang-link) { color: #00d084; }
.mbwp.mbwp .hero .lang-link:hover { color: #e8eaed; }
.mbwp.mbwp .hero-art { opacity: .18; }
.mbwp.mbwp .hero-art g[stroke] { stroke: #00d084; }
.mbwp.mbwp .hero-art :is(g[fill],path[fill]) { fill: #00d084; }
.mbwp.mbwp .tier.middle { background: #e8eaed; }
.mbwp.mbwp .tier.base { background: #bdc1c6; }
.mbwp.mbwp .fill { background: #bdc1c6; }
.mbwp.mbwp .contact {
  background: radial-gradient(ellipse at 0% 115%, #303134 0%, transparent 45%),
    radial-gradient(ellipse at 50% 135%, #303134 0%, transparent 47%),
    radial-gradient(ellipse at 100% 125%, #5f6368 0%, transparent 45%), var(--mb-ink);
  color: #e8eaed; border-color: #303134;
}
.mbwp.mbwp .contact h2 { color: #e8eaed; }
.mbwp.mbwp .contact :is(p,.contact-info,.project-links a > span) { color: #bdc1c6; }
.mbwp.mbwp .contact :is(.kicker,a:not(.button),.project-links b) { color: #00d084; }
.mbwp.mbwp .contact .project-links { border-color: #5f6368; }
.mbwp.mbwp .contact .project-links a:hover b { color: #e8eaed; }
.mbwp.mbwp a.button { background: var(--mb-gradient); color: #000000; }
.mbwp.mbwp a.button:hover, .mbwp.mbwp a.button:focus-visible { background: #e8eaed; color: #000000; border-color: #00d084; }
.mbwp.mbwp a.button:active { background: #00d084; color: #000000; }
.mbwp.mbwp :is(.hero,.contact) a:focus-visible { outline-color: #f2754f; }
.mbwp.mbwp .footer { background: #000000; color: #bdc1c6; border-color: #303134; }

/* Full-page brand treatment: user requested the palette across all sections. */
.mbwp.mbwp {
  --bg: #000000; --panel: #0f0f0f; --text: #e8eaed;
  --muted: #bdc1c6; --line: #303134; --green: #00d084;
  --orange: #f2754f;
  background: var(--bg); color: var(--text); color-scheme: dark;
}
.mbwp.mbwp .book, .mbwp.mbwp .content { background: var(--bg); }
.mbwp.mbwp :is(h1,h2,h3,h4) { color: var(--text); }
.mbwp.mbwp :is(.fact span,.scope h3,.task-types li,.chart-title,.bar-row b,.fit b,.delivery,.mini-flow) { color: var(--text); }
.mbwp.mbwp .facts { background: #0f0f0f; }
.mbwp.mbwp .fact strong, .mbwp.mbwp .expert-count strong { color: #00d084; }
.mbwp.mbwp .fact:nth-child(2) strong { color: #00d084; }
.mbwp.mbwp .fact:nth-child(3) strong { color: #f2754f; }
.mbwp.mbwp .fact:nth-child(4) strong { color: #f2754f; }
.mbwp.mbwp .section { position: relative; }
.mbwp.mbwp .section::before {
  content: ''; position: absolute; left: 0; top: 0;
  width: 100%; height: 1px; background: var(--mb-gradient); opacity: .65;
  pointer-events: none;
}
.mbwp.mbwp .scope, .mbwp.mbwp .mini-flow { background: #0f0f0f; border-color: #5f6368; }
.mbwp.mbwp .scope { border-left-color: #00d084; }
.mbwp.mbwp .coverage span { background: #0f0f0f; color: #e8eaed; }
.mbwp.mbwp .track { background: #303134; }
.mbwp.mbwp .fill { background: #9aa0a6; }
.mbwp.mbwp .fill.highlight { background: #00d084; }
.mbwp.mbwp .tier.top { background: #303134; color: #e8eaed; border-color: #5f6368; }
.mbwp.mbwp .tier.middle { background: #5f6368; color: #e8eaed; border-color: #9aa0a6; }
.mbwp.mbwp .tier.base { background: #bdc1c6; color: #000000; border-color: #bdc1c6; }
.mbwp.mbwp .finding-label, .mbwp.mbwp .service .label { color: #f2754f; }
.mbwp.mbwp .journey article:nth-child(2) .step { color: #f2754f; }
.mbwp.mbwp .journey article:nth-child(3) .step { color: #f2754f; }
.mbwp.mbwp a:hover { color: #e8eaed; }
.mbwp.mbwp :is(a,button):focus-visible { outline-color: #f2754f; }
.mbwp.mbwp a.button:hover, .mbwp.mbwp a.button:focus-visible { color: #000000; }

</style>
<div class="mbwp">
<div class="book">
<header class="hero"><svg class="hero-art" viewBox="0 0 420 420" aria-hidden="true"><g stroke="#00d084" fill="none"><circle cx="210" cy="210" r="175" opacity=".4"></circle><circle cx="210" cy="210" r="130" opacity=".35"></circle><circle cx="210" cy="210" r="80" opacity=".5"></circle><path d="M210 35v350M35 210h350M86 86l248 248M86 334 334 86" opacity=".2"></path><path d="m210 55 130 115-38 147-166 15-66-157Z" stroke-width="2" fill="#00d084" fill-opacity=".08"></path></g><g fill="#00d084"><circle cx="210" cy="55" r="5"></circle><circle cx="340" cy="170" r="5"></circle><circle cx="302" cy="317" r="5"></circle><circle cx="136" cy="332" r="5"></circle><circle cx="70" cy="175" r="5"></circle></g></svg>
<p class="kicker">面向模型的运动健康 AI 评测</p><p class="definition">让运动健康 AI 的能力可衡量、可比较、可改进。</p><p class="description">MOVEBENCH 源自 Keep 十余年的运动健康内容实践，为运动健康 AI 提供科学的评测基准与数据。以真实场景识别模型的能力短板，以专业标准支持模型迭代，帮助模型团队持续提升运动健康专业能力与实践指导能力。欢迎阅读文章的<a class="lang-link" href="/evaluation-framework/" target="_blank" rel="noopener">英文版</a>。</p><div class="hero-actions"><small>真实场景数据集 × 专业评测标准 × 三重 AI 裁判</small></div></header>
<section class="facts" aria-label="MOVEBENCH 核心数据"><div class="fact"><strong>809</strong><span>条真实场景数据</span><p>专业问答 · 训练方案 · 数据解读</p></div><div class="fact"><strong>100%</strong><span>主流模型覆盖</span><p>统一标准评测 · 持续扩展覆盖</p></div><div class="fact"><strong>4</strong><span>大专业领域</span><p>运动训练 · 营养饮食<br>康复防伤 · 运动医学</p></div><div class="fact"><strong>10</strong><span>类任务形态</span><p>问答、方案、数据与多模态任务</p></div></section>
<div class="content">
<section aria-labelledby="mb-sec-1" class="section"><div class="section-top"><span class="number">01 /</span><small>THE MOVEBENCH FRAMEWORK</small></div><h2 id="mb-sec-1">一套面向真实场景的运动健康 AI 评测体系</h2><p class="muted">真实场景数据、专业领域知识与多裁判评测相结合，从用户需求出发，评估模型在安全、专业与体验上的表现。</p><div class="capabilities">
<article><span>数据集</span><h3>还原用户视角的真实场景</h3><p>通过真实用户的运动场景提炼并构建数据，覆盖专业问答、训练方案、数据解读三类核心能力。</p></article>
<article><span>覆盖</span><h3>面向运动健康多类任务</h3><p>围绕运动训练、营养饮食、康复防伤与运动医学，组织不同场景、用户与输出形态的评测。</p></article>
<article><span>专家</span><h3>以专业判断校准评测</h3><p>将领域专家的判断用于评分细则审校、争议复核与安全红线核验，让评测贴近实践要求。</p></article>
<article><span>方法</span><h3>科学标准与三重 AI 裁判</h3><p>SPE 三层评测架构：安全、专业、体验，结合三重 AI 裁判与专家校准，确保评测依据明确、问题可追溯。</p></article>
<article><span>实测</span><h3>主流模型横向比较</h3><p>以统一框架开展模型实测，通过分场景、分能力结果，呈现模型优势与改进空间。</p></article>
<article><span>服务</span><h3>从能力评估到迭代支持</h3><p>公开基准、诊断报告、定制评测集与专家校准，将评测结果用于模型研发与版本决策。</p></article>
</div><div class="scope"><h3>10 类任务形态，覆盖运动健康 AI 多元输出</h3><ol class="task-types"><li>专业知识问答</li><li>个性化训练方案</li><li>营养饮食分析与建议</li><li>运动健康数据分析解读</li><li>AIGC 生成课程</li><li>AIGC 视频</li><li>AIGC 图像</li><li>实时语音</li><li>结构化标签</li><li>AI Agent</li></ol><small>具体评测场景、模态与交付范围，按合作需求确认。</small></div></section>
<section aria-labelledby="mb-sec-2" class="section"><div class="section-top"><span class="number">02 /</span><small>EVIDENCE THAT MATTERS</small></div><h2 id="mb-sec-2">行业实测：让运动健康能力差异清晰可见</h2><p class="muted">MOVEBENCH 横评显示：模型在知识问答中得分较高，面对需要综合约束的课程编排任务时，平均表现下降。</p><div class="evidence"><div class="chart" role="img" aria-label="参评模型平均得分率：知识问答 0.91，数据解读 0.87，课程编排 0.77。"><p class="chart-title">参评模型 · 分场景平均得分率</p><div class="bar-row"><span>知识问答</span><div class="track"><div class="fill" style="width:91%"></div></div><b>0.91</b></div><div class="bar-row"><span>数据解读</span><div class="track"><div class="fill" style="width:87%"></div></div><b>0.87</b></div><div class="bar-row"><span>课程编排</span><div class="track"><div class="fill highlight" style="width:77%"></div></div><b>0.77</b></div></div><div class="finding"><span class="finding-label">个体适配 · 综合约束 · 方案编排</span><h3>个性化训练方案能力差距</h3><p>通过真实场景数据，考察模型在用户特征、身体状态与训练目标等约束下的方案编排表现，为个性化训练能力的比较与改进提供依据。</p></div></div></section>
<section aria-labelledby="mb-sec-3" class="section"><div class="section-top"><span class="number">03 /</span><small>HOW WE EVALUATE</small></div><h2 id="mb-sec-3">SPE 三层评测架构</h2><p class="spe-summary">安全 Safety · 专业 Professional · 体验 Experience</p><p class="muted">源自 Keep 运动健康内容实践，通过真实用户的运动场景提炼并构建数据，将专业要求转化为可执行的评分细则。</p><div class="methods"><div class="pyramid" role="img" aria-label="评测标准金字塔：底层安全、中层专业、顶层体验"><div class="tier top"><span class="spe-letter">E</span>体验<small>Experience</small><small>需求理解 · 服务价值</small></div><div class="tier middle"><span class="spe-letter">P</span>专业<small>Professional</small><small>科学准确 · 个体适配</small></div><div class="tier base"><span class="spe-letter">S</span>安全<small>Safety</small><small>风险识别 · 红线约束</small></div></div><div class="method-list"><div><h3>结构化评分标准与可追溯结果</h3><p>从信息完整性、专业性到个体化匹配，为不同任务配置具体评分项，保留分项结果。</p></div><div><h3>三重 AI 裁判，降低单一判断依赖</h3><p>开放式任务由三位 AI 裁判独立评分，再按一致性与聚合规则形成结果；安全红线优先于正向得分。</p></div><div><h3>专家评测与校准，支撑问题归因</h3><p>结合多维打分、成对盲测与错因标注，支持争议复核、版本比较和问题归因。</p></div></div></div><div class="mini-flow"><span>真实场景</span><span class="flow-arrow" aria-hidden="true">→</span><span>评分细则</span><span class="flow-arrow" aria-hidden="true">→</span><span>多裁判评测</span><span class="flow-arrow" aria-hidden="true">→</span><span>分项诊断</span><span class="flow-arrow" aria-hidden="true">→</span><span>版本复评</span></div></section>
<section aria-labelledby="mb-sec-4" class="section"><div class="section-top"><span class="number">04 /</span><small>WHAT YOUR TEAM GETS</small></div><h2 id="mb-sec-4">四类评测服务，共用一套专业基准</h2><p class="muted">从公开基准与榜单，到评测诊断、定制数据集与专家校准，为模型厂商提供覆盖能力定位、问题归因与版本迭代的评测服务。</p><div class="services"><article class="service"><p class="label">01 · 能力定位</p><h3>公开基准与榜单</h3><p class="fit"><b>适合</b>模型厂商 · 垂类模型团队 · 评测工程师</p><p>基于公开数据集与统一评分标准，开展模型横评与能力定位，让运动健康领域表现可比较。</p><div class="delivery"><b>交付内容</b><span>综合得分 · 任务类型分项 · 横向定位</span></div></article><article class="service"><p class="label">02 · 场景定制</p><h3>定制评测集与标准</h3><p class="fit"><b>适合</b>有专项场景与私有评测需求的团队</p><p>围绕减脂、营养、康复、专项跑步与穿戴数据等场景，定制评测数据与评分细则，搭建私有化评测数据集。</p><div class="delivery"><b>交付内容</b><span>场景评测集 · 评分细则 · 参考答案标注</span></div></article><article class="service"><p class="label">03 · 专家校准</p><h3>LLM-as-Judge 与专家校准</h3><p class="fit"><b>适合</b>持续优化模型、校准裁判与复评版本的团队</p><p>结合专家判定、对抗测试与版本复评，开展裁判校准、错因分析和争议核验，支持模型持续优化。</p><div class="delivery"><b>交付内容</b><span>评测报告 · 错因分析 · 专家校准与咨询</span></div></article><article class="service"><p class="label">04 · 诊断分析</p><h3>评测诊断报告</h3><p class="fit"><b>适合</b>需要定位能力短板的模型与应用团队</p><p>真实场景 × 全流程能力评估，呈现综合得分、任务类型分项与能力热力图，将能力短板转化为明确的改进方向。</p><div class="delivery"><b>交付内容</b><span>能力热力图 · 分项结果 · 归因分析 · JSON / Excel</span></div></article></div><div class="coverage"><span>运动训练</span><span>营养饮食</span><span>康复防伤</span><span>运动医学</span><span>穿戴数据解读</span></div></section>
<section aria-labelledby="mb-sec-5" class="section"><div class="section-top"><span class="number">05 /</span><small>START WITH YOUR USE CASE</small></div><h2 id="mb-sec-5">从最核心的场景开始</h2><div class="journey"><article><p class="step">01</p><h3>明确核心评测目标</h3><p>提供模型版本、目标应用场景，以及希望验证的能力或风险。</p></article><article><p class="step">02</p><h3>共同确认评测方案</h3><p>沟通数据集范围、评分标准、评测方式和交付内容，明确合作安排。</p></article><article><p class="step">03</p><h3>评测结果驱动版本迭代</h3><p>查看分项表现与问题归因，并按需要开展版本复评或专项评测。</p></article></div></section>
<section aria-labelledby="mb-sec-6" class="section expert-section" style="border-bottom:0"><div class="section-top"><span class="number">06 /</span><small>SENIOR EXPERT PANEL</small></div><div class="expert-intro"><div><h2 id="mb-sec-6">资深专家团</h2><p class="muted">汇聚一线执教、临床实践与学术研究力量，以专业判断审定标准、核验风险、解析模型能力短板。</p></div><div class="expert-count"><strong>100<span>+</span></strong><p>位资深专家</p></div></div>
<div class="expert-credentials"><article><span>训练 / 教练</span><h3>资深执教与培训经验</h3><p>涵盖 Master Trainer、国家级体能教练及 CSCS 等认证背景，具备专业运动队执教、教练培训与课程建设经验。</p></article><article><span>康复 / 运动医学</span><h3>临床判断与运动防护</h3><p>涵盖运动医学与康复科医师、物理治疗师、运动防护专家，具备队伍服务、临床康复与专业指南编写经验。</p></article><article><span>运动营养</span><h3>长期实践与专项支持</h3><p>涵盖注册营养师与运动营养从业者，具有多年专项实践，以及运动队营养支持、专业课程与指南建设经验。</p></article><article><span>学术 / 科研</span><h3>科学研究与标准建设</h3><p>涵盖高校教师、研究人员与博士背景专家，具备科研课题、核心期刊论文及专业教材编写经验。</p></article></div>
<p class="expert-baseline">专家资质涵盖运动、体育、医学、康复、营养等相关专业的本科及以上学历，以及相应领域的专业认证与实践成果。</p>
<div class="expert-coverage"><h3>11 个专业领域，覆盖多元运动健康场景</h3><ul><li>力量训练 / 徒手健身 / 操舞</li><li>体能与功能性训练</li><li>跑步与耐力运动</li><li>减脂与体重管理</li><li>康复与损伤预防</li><li>运动医学与运动生理</li><li>运动营养</li><li>瑜伽 / 普拉提 / 柔韧与呼吸</li><li>特殊人群：孕产、老年、青少年、慢病</li><li>运动心理与行为改变</li><li>竞技专项训练</li></ul></div>
<div class="mini-flow expert-value"><span>评分标准共建</span><span class="flow-arrow" aria-hidden="true">·</span><span>安全红线核验</span><span class="flow-arrow" aria-hidden="true">·</span><span>争议结果裁决</span><span class="flow-arrow" aria-hidden="true">·</span><span>模型改进建议</span></div></section>
</div>
<section class="contact" id="contact" aria-labelledby="mb-contact-title"><p class="kicker">让运动健康 AI 的能力可衡量、可比较、可改进</p><h2 id="mb-contact-title">与 MOVEBENCH 合作，<br>让您的模型在运动健康领域更进一步</h2><p>面向模型厂商、垂类模型团队与评测工程师，提供专业评测基准与合作支持。联系我们，了解评测样例、报告形式与适合您的合作方案。</p><div class="hero-actions"><a class="button" href="mailto:benchmarkcontact@keep.com?subject=MOVEBENCH%20%E8%AF%84%E6%B5%8B%E5%90%88%E4%BD%9C%E5%92%A8%E8%AF%A2">联系评测团队 <span aria-hidden="true">↗</span></a></div><div class="contact-info"><a href="mailto:benchmarkcontact@keep.com">benchmarkcontact@keep.com</a><span>微信：MBM-2026</span></div><nav class="project-links" aria-label="MOVEBENCH 项目资源"><a href="https://huggingface.co/datasets/KeepaceAI/MoveBench" target="_blank" rel="noopener noreferrer"><b>Hugging Face <span aria-hidden="true">↗</span></b><span>huggingface.co/datasets/KeepaceAI/MoveBench</span></a><a href="https://github.com/Keep-Tech/MoveBench" target="_blank" rel="noopener noreferrer"><b>GitHub <span aria-hidden="true">↗</span></b><span>github.com/Keep-Tech/MoveBench</span></a></nav></section>
</div>
</div>
{{< /rawhtml >}}
