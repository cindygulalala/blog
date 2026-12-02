---
title: "【评测报告】Qwen-4-Max"
date: "2026-11-26T04:17:00+00:00"
lastmod: "2026-11-26T04:26:24+00:00"
categories: ["evaluation-report"]
summary: "MOVEBENCH Report #2: Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips, English… "
---
{{< rawhtml >}}
<p class="wp-block-paragraph">MOVEBENCH Report #2: Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips, <a href="/posts/report-qwen-4-max-en/" data-type="link" data-id="/posts/report-qwen-4-max-en/" target="_blank" rel="noopener">English Version</a></p>



<!-- MOVEBENCH Report #2 · Qwen-4-Max · WordPress 嵌入片段 -->
<!-- 状态：待确认稿。已按 movebench-blog-publish 审查；全部数值、表格、口径与边界取自 Hugging Face 原文 https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r -->
<!-- 页面 h1 主标题由 WordPress 后台「标题」字段单独填写，本正文片段不输出 h1、品牌页眉或页脚。 -->
<!-- 发布技术提示 1：本画布 max-width 1080px，须把自定义 HTML 区块设为「宽对齐」或「全宽对齐」。 -->
<!-- 发布技术提示 2：正文与表格均为静态 HTML，无脚本依赖；原文图表以文字与数值表格呈现，外链图片与资源链接见参考资料。 -->
<!-- [待确认：作者、审阅者、发布日期、更新日期。原文作者 Yitong Li、发布日 2026-11-19 属源文信息，转载到官网需确认署名授权与本地发布日期。] -->
<style>
.mr2{--bg:#000000;--panel:#0f0f0f;--ink:#e8eaed;--muted:#9aa0a6;--dim:#9aa0a6;--mint:#00d084;--mint2:#00d084;--green:#00d084;--orange:#f2754f;--orange2:#f2754f;--line:#303134;--line2:#303134}
.mr2,.mr2 *{box-sizing:border-box}
.mr2{margin:0 auto;max-width:100%;background:var(--bg);color:var(--ink);font-family:var(--mb-font);-webkit-font-smoothing:antialiased;line-height:1.6}
.mr2 a{color:var(--mint2);text-decoration:none;border-bottom:1px solid var(--line2)}
.mr2 a:hover{color:var(--mint)}
.mr2 h2,.mr2 h3,.mr2 p,.mr2 ol,.mr2 ul,.mr2 figure{margin:0}
.mr2 ol,.mr2 ul{padding:0;list-style:none}
.mr2 svg{display:block;max-width:100%}
.mr2 .wrap{padding:0}
.mr2 .sec{padding:34px 0;border-bottom:1px solid var(--line)}
.mr2 .sec:last-child{border-bottom:0}
.mr2 .sh{display:flex;align-items:center;gap:13px;margin-bottom:20px}
.mr2 .sh .ix{font-size:13px;letter-spacing:1px;color:var(--mint);border:1px solid var(--line2);border-radius:var(--mb-r-control);padding:3px 7px;line-height:1}
.mr2 .sh h2{font-size:var(--mb-fs-h3);font-weight:600;letter-spacing:.3px;color:#e8eaed}
.mr2 .sh .en{margin-left:auto;font-size:13px;letter-spacing:2px;color:var(--dim)}
.mr2 .lead{font-size:17px;line-height:1.8;color:#bdc1c6}
.mr2 .lead+.lead{margin-top:12px}
.mr2 .lead b{color:var(--mint2);font-weight:600}
.mr2 h3.sub{font-size:15px;color:#e8eaed;font-weight:600;margin:26px 0 10px;padding-left:11px;border-left:2px solid var(--mint)}
.mr2 .note{font-size:13px;line-height:1.85;color:var(--muted);margin-top:14px;padding-left:12px;border-left:2px solid var(--line2)}
.mr2 .todo{font-size:13px;line-height:1.85;color:var(--orange2);margin-top:14px;padding:10px 14px;border:1px dashed #303134;background:#0f0f0f;border-radius:var(--mb-r-control)}
.mr2 .kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:22px 0}
.mr2 .kpi{padding:20px 16px;min-width:0}
.mr2 .kpi:first-child{padding-left:0}
.mr2 .kpi+.kpi{border-left:1px solid var(--line)}
.mr2 .kpi strong{display:block;font-size:var(--mb-fs-h2);font-weight:500;letter-spacing:-1px;color:var(--mint);line-height:1.15;font-variant-numeric:tabular-nums}
.mr2 .kpi span{display:block;font-size:13px;color:#e8eaed;margin-top:6px}
.mr2 .kpi p{font-size:13px;line-height:1.7;color:var(--dim);margin-top:4px}
.mr2 .finds{display:grid;gap:10px;margin-top:20px}
.mr2 .find{display:grid;grid-template-columns:34px minmax(0,1fr);gap:14px;border:1px solid var(--line);background:var(--panel);border-radius:var(--mb-r-control);padding:15px 17px}
.mr2 .find .num{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#1a1b1d;border:1px solid var(--line2);color:var(--mint);font-size:13px;font-weight:600}
.mr2 .find h3{font-size:13px;color:#e8eaed;font-weight:600;margin-bottom:4px}
.mr2 .find p{font-size:13px;line-height:1.85;color:#bdc1c6}
.mr2 .find b{color:var(--mint2);font-weight:600}
.mr2 .tblwrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--mb-r-control);margin:16px 0}
.mr2 table{width:100%;border-collapse:collapse;font-size:13px;color:#bdc1c6}
.mr2 th,.mr2 td{padding:11px 13px;text-align:right;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}
.mr2 thead th{background:#0f0f0f;color:var(--muted);font-weight:500;font-size:13px;letter-spacing:.3px;border-bottom:1px solid var(--line2)}
.mr2 th:first-child,.mr2 td:first-child{text-align:left;color:#e8eaed}
.mr2 tbody tr:last-child td{border-bottom:0}
.mr2 tbody tr:hover{background:#0f0f0f}
.mr2 td.hi{color:var(--mint2);font-weight:600}
.mr2 td.lo{color:var(--orange2)}
.mr2 .cap{font-size:13px;line-height:1.8;color:var(--dim);margin:8px 0 0}
.mr2 .bullets{margin:12px 0 0;display:grid;gap:8px}
.mr2 .bullets li{position:relative;padding-left:16px;font-size:13px;line-height:1.9;color:#bdc1c6}
.mr2 .bullets li:before{content:"";position:absolute;left:2px;top:11px;width:5px;height:5px;border-radius:50%;background:var(--green)}
.mr2 .bullets li b{color:var(--mint2);font-weight:600}
.mr2 .callout{margin:20px 0;padding:15px 18px;border:1px solid #5f6368;background:linear-gradient(160deg,#1a1b1d,var(--panel));border-radius:var(--mb-r-control);font-size:13px;line-height:1.9;color:#e8eaed}
.mr2 .callout b{color:var(--mint2);font-weight:600}
.mr2 .warn{margin:20px 0;padding:15px 18px;border:1px solid #303134;background:#0f0f0f;border-radius:var(--mb-r-control);font-size:13px;line-height:1.9;color:#e8eaed}
.mr2 .warn b{color:var(--orange2);font-weight:600}
.mr2 .formula{font-size:13px;color:#e8eaed;background:var(--panel);border:1px solid var(--line);border-radius:var(--mb-r-control);padding:14px 16px;margin:14px 0;line-height:1.9}
.mr2 .formula b{color:var(--mint2)}
.mr2 .refbox{border:1px solid var(--line);background:var(--panel);border-radius:var(--mb-r-control);padding:18px 20px;margin-top:16px}
.mr2 .refbox h3{font-size:13px;color:#e8eaed;margin-bottom:10px}
.mr2 .refbox ul{display:grid;gap:9px}
.mr2 .refbox li{font-size:13px;line-height:1.8;color:#bdc1c6}
.mr2 .refbox li b{color:#e8eaed;font-weight:600}
.mr2 .meta{font-size:13px;line-height:1.9;color:var(--dim);margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}
@media(max-width:100%){
.mr2 .wrap{padding:0}
.mr2 .kpis{grid-template-columns:repeat(2,minmax(0,1fr))}
.mr2 .kpi:nth-child(3){grid-column:1 / -1;border-left:0;border-top:1px solid var(--line)}
}
@media(max-width:640px){
.mr2 .wrap{padding:0}
.mr2 .sh h2{font-size:19px}
.mr2 .sh .en{display:none}
.mr2 .kpis{grid-template-columns:1fr}
.mr2 .kpi{padding:16px 0}
.mr2 .kpi+.kpi{border-left:0;border-top:1px solid var(--line)}
.mr2 .kpi:nth-child(3){grid-column:auto}
.mr2 .find{grid-template-columns:1fr;gap:8px}
.mr2 .find .num{width:30px;height:30px}
.mr2 table{font-size:13px}
.mr2 th,.mr2 td{padding:9px 8px}
}
</style>
<div class="mr2"><div class="wrap">

<section class="sec">
<div class="sh"><span class="ix">00</span><h2>核心发现</h2><span class="en">KEY FINDINGS</span></div>
<p class="lead">Qwen-4-Max 在运动健康能力上带来显著升级：恢复了上一代减弱的专业深度，并取得 Qwen-Max 系列最高的综合表现。但在这些提升之下，存在一个值得关注的反向趋势——客观知识准确率出现下滑。</p>
<p class="lead">本报告对 Qwen-3-Max、Qwen-3.8-Max、Qwen-4-Max 三代模型进行分析，得到四项关键发现：</p>
<div class="kpis">
<div class="kpi"><strong>95.0<small>%</small></strong><span>综合得分（系列最高）</span><p>Qwen-4-Max</p></div>
<div class="kpi"><strong>93.3</strong><span>开放题得分</span><p>三代由 80.6 升至 93.3</p></div>
<div class="kpi"><strong>0.6<small>%</small></strong><span>低分回答占比</span><p>由 13.0% 降至 0.6%</p></div>
<div class="kpi"><strong>97.4<small>%</small></strong><span>多选知识问答</span><p>由 100.0% 降至 97.4%</p></div>
</div>
<div class="finds">
<div class="find"><span class="num">1</span><div><h3>模型更强，也更稳定</h3><p>综合得分达系列最高的 <b>95.0%</b>，开放题得分三代由 80.6 升至 93.3；低分回答占比从 13.0% 降至 <b>0.6%</b>。</p></div></div>
<div class="find"><span class="num">2</span><div><h3>专业深度得到恢复</h3><p>在上一代下滑或停滞的四项核心专业能力——专业准确度、数据分析质量、专业边界、分析推理质量——均回升至系列新高。</p></div></div>
<div class="find"><span class="num">3</span><div><h3>客观知识准确率首次下滑</h3><p>尽管开放题表现大幅提升，客观准确率首次出现下降；多选知识问答由 100.0% 降至 <b>97.4%</b>，降幅最明显。</p></div></div>
<div class="find"><span class="num">4</span><div><h3>仅有综合分不足以判断进展</h3><p>开放题表现与客观准确率出现分化，说明需要细粒度能力评估与持续的回归测试。</p></div></div>
</div>
<p class="note">这些发现共同说明：评估模型的进步，不能只看综合基准分数。</p>
</section>

<section class="sec">
<div class="sh"><span class="ix">01</span><h2>整体表现：更强、更稳定</h2><span class="en">OVERALL PERFORMANCE</span></div>
<p class="lead">三代 Qwen-Max 在运动健康综合能力上持续提升。Qwen-4-Max 是本次评估中系列最强版本，三项任务分与三个评价层面均有提升。</p>

<h3 class="sub">1.1 抬高性能下限</h3>
<div class="tblwrap"><table>
<thead><tr><th>指标</th><th>Qwen-3-Max</th><th>Qwen-3.8-Max</th><th>Qwen-4-Max</th></tr></thead>
<tbody>
<tr><td>综合得分</td><td>87.3%</td><td>91.2%</td><td class="hi">95.0%</td></tr>
<tr><td>开放题得分</td><td>80.6%</td><td>86.8%</td><td class="hi">93.3%</td></tr>
<tr><td>客观准确率</td><td>98.1%</td><td class="hi">98.4%</td><td class="lo">97.7%</td></tr>
<tr><td>满分回答占比</td><td class="hi">21.6%</td><td>10.8%</td><td class="hi">21.6%</td></tr>
<tr><td>低分回答占比</td><td>13.0%</td><td>3.2%</td><td class="hi">0.6%</td></tr>
</tbody></table></div>
<p class="cap">表 1：三代模型整体指标。数值为原文披露的展示值（百分制），绿色为该项最高值、橙色为该项最低值。</p>
<ul class="bullets">
<li><b>综合分持续提升</b>：由 87.3% 升至 95.0%；开放题得分三代提升 12.7 个百分点。</li>
<li><b>性能下限明显抬高</b>：低分回答占比由 13.0% 降至 0.6%，落入基准低分区间的回答大幅减少。</li>
<li><b>高质量回答回升</b>：满分回答占比由 Qwen-3.8-Max 的 10.8% 回升至 21.6%，与 Qwen-3-Max 持平。</li>
</ul>
<p class="lead" style="margin-top:14px">Qwen-4-Max 同时改善了性能分布的两端：既减少低分回答，又恢复了满足全部适用评分标准的回答占比。这种稳定性对运动健康应用尤为重要——一条不可靠的回答，足以抵消平均表现良好带来的价值。</p>

<h3 class="sub">1.2 三项任务全面提升</h3>
<p class="lead">MOVEBENCH 评估三项核心运动健康任务：</p>
<ul class="bullets">
<li><b>训练方案生成（PG）</b>：生成个性化训练计划，需考虑用户目标、体能水平、身体限制、可用器械与实际约束。</li>
<li><b>数据分析（DA）</b>：解读运动记录，识别有意义的变化模式，并给出有依据的建议。</li>
<li><b>知识问答（QA）</b>：准确回答运动健康问题、纠正错误认知，并识别专业边界。</li>
</ul>
<p class="lead" style="margin-top:14px">三项任务在三代中均有持续提升，但提升幅度与发生时点不同。<b>训练方案生成</b>的累计提升最大，由 80.4 升至 91.9，提升 11.5 分，补齐了此前系列最弱的任务；<b>数据分析</b>在最新一代提升最大，由 91.8 升至 95.9，较上一代提升 4.1 分；<b>知识问答</b>仍是最高分任务，综合得分达 97.0，但这一综合结果掩盖了客观评测集内部的下滑（见第 03 节）。最强与最弱任务之间的差距由 10.2 分收窄至 5.1 分。</p>
<p class="note">原文图 2（三项任务表现对比）见参考资料中的源文链接；本节数值均取自原文正文与表图说明。</p>

<h3 class="sub">1.3 安全、专业、体验同步提升</h3>
<p class="lead">MOVEBENCH 用三个互补层面对开放题回答进行评估：安全（Safety）、专业（Professional）、体验（Experience）。三个层面的综合得分逐代提升：</p>
<ul class="bullets">
<li><b>安全</b>累计提升最大，由 78.3 升至 95.3（+17.0 分），从最初最弱的层面变为 Qwen-4-Max 中得分最高的层面。</li>
<li><b>专业</b>由 82.3 升至 92.9，其中最新一代提升 7.2 分。</li>
<li><b>体验</b>由 74.1 升至 88.6，反映回答的实用性与表达呈现更强。</li>
</ul>
<p class="lead" style="margin-top:14px">这些结果确立了整体向好的轨迹。但任务层面与层面综合分的提升，并不能解释具体是哪些能力发生了变化、是否有单项能力出现回退。要理解 Qwen-4-Max 最重要的变化，需要在更细的粒度上观察其专业能力。</p>
</section>

<section class="sec">
<div class="sh"><span class="ix">02</span><h2>核心发现：专业深度得到恢复</h2><span class="en">PROFESSIONAL DEPTH</span></div>
<p class="lead">Qwen-4-Max 最值得关注的改进不是更高的综合分，而是上一代减弱或停滞的领域专业能力得到恢复。在运动健康场景中，专业深度不止于事实性知识：模型还需要核验用户数据、得出有科学依据的结论、识别自身专业边界，并能推演复杂情境。</p>

<h3 class="sub">2.1 四项核心专业能力呈 V 型恢复</h3>
<div class="tblwrap"><table>
<thead><tr><th>专业维度</th><th>Qwen-3-Max</th><th>Qwen-3.8-Max</th><th>Qwen-4-Max</th></tr></thead>
<tbody>
<tr><td>专业准确度</td><td>86.9</td><td class="lo">79.5</td><td class="hi">90.3</td></tr>
<tr><td>数据分析质量</td><td>88.4</td><td class="lo">84.9</td><td class="hi">94.2</td></tr>
<tr><td>专业边界</td><td>91.2</td><td>89.9</td><td class="hi">97.4</td></tr>
<tr><td>分析推理质量</td><td>92.2</td><td>92.0</td><td class="hi">98.2</td></tr>
</tbody></table></div>
<p class="cap">表 2：四项核心专业维度在开放题评测集上的三代得分（原文表）。</p>
<p class="lead">Qwen-3.8-Max 的综合得分高于 Qwen-3-Max，但上述四项专业维度中有三项下降，分析推理基本持平。其中专业准确度由 86.9 降至 79.5，下降 7.4 分——尽管模型整体表现在提升。Qwen-4-Max 扭转了这一趋势：四项专业维度全部恢复，并超过此前各自的最高值。</p>
<div class="callout">这不只是整体性能提升：<b>Qwen-4-Max 恢复的是此前被削弱的具体专业能力</b>。这也说明综合分会误导判断——一次看似成功的模型升级，可能掩盖对领域应用尤为重要的能力回退。</div>

<h3 class="sub">2.2 数据核验是最大单项提升</h3>
<p class="lead">除恢复原有能力外，Qwen-4-Max 在系列长期偏弱的一个维度上也有明显进步：主动数据核验。该维度评估模型在得出结论或给出建议前，能否识别出可能异常、不一致或不可靠的用户数据。</p>
<p class="lead">这一能力在运动健康场景中尤其重要：运动记录与可穿戴设备测量可能包含错误、缺失或需要额外背景信息才能解释的数值；把每条输入都当作可靠数据，可能导致不恰当的结论。数据核验得分由 Qwen-3-Max 的 61.6 升至 Qwen-3.8-Max 的 69.8，再到 Qwen-4-Max 的 <b>88.5</b>——这是最新一代中单项维度提升最大的一项。两项相关能力也有明显提升：专业准确度 79.5 → 90.3，数据分析质量 84.9 → 94.2。</p>
<p class="note">这些结果表明，在核验信息、解读数据、形成有专业依据的结论方面，评测表现更强；Qwen-4-Max 的提升不止体现在回答的表达上，也体现在支撑科学运动健康指导的若干具体能力上。</p>

<h3 class="sub">2.3 哪些能力提升最多</h3>
<p class="lead">为区分「特别强的提升」与「随整体提升而上涨的项目」，原文以开放题综合分的变化为基准观察维度级变化。Qwen-3.8-Max 到 Qwen-4-Max 的开放题综合分提升 6.5 分，单个维度的相对变化定义为：</p>
<div class="formula"><b>相对变化 Δ</b> = 该维度得分变化 − 开放题综合得分变化</div>
<p class="lead">相对变化为正，表示该维度的提升幅度超过开放题综合分；为负表示其提升幅度小于综合分提升，<b>并不必然意味着能力回退</b>。按这一比较口径，数据核验、专业准确度、数据分析质量是相对提升最突出的三项；结构化呈现、专业边界、分析推理、风险识别与可行动性也有提升。</p>
<p class="lead">其中许多维度本身已处于较高绝对水平，提升幅度较小不应被解读为能力下降。但有两个开放题维度出现小幅绝对下降：</p>
<ul class="bullets">
<li>可理解性：98.4 → 97.4</li>
<li>训练方案设计安全性：90.0 → 89.7</li>
</ul>
<p class="note">两项变化幅度都不大，但仍与回退监测相关——尤其是训练安全在现实应用中的重要性。维度级结果表明：Qwen-4-Max 的提升是广泛的，但并不均匀；最强的提升集中在专业与数据相关能力，个别单项仍需持续关注。</p>
</section>

<section class="sec">
<div class="sh"><span class="ix">03</span><h2>反向趋势：客观知识准确率下滑</h2><span class="en">OBJECTIVE ACCURACY</span></div>
<p class="lead">与开放题的大幅提升相对，客观评测集呈现出不同轨迹：在本次评估的三代模型中，客观准确率首次出现下降。</p>

<h3 class="sub">3.1 客观准确率首次下降</h3>
<div class="tblwrap"><table>
<thead><tr><th>客观评测指标</th><th>Qwen-3-Max</th><th>Qwen-3.8-Max</th><th>Qwen-4-Max</th></tr></thead>
<tbody>
<tr><td>总体准确率</td><td>98.1%</td><td class="hi">98.4%</td><td class="lo">97.7%</td></tr>
<tr><td>知识问答</td><td class="hi">100.0%</td><td class="hi">100.0%</td><td class="lo">97.4%</td></tr>
<tr><td>数据分析</td><td class="hi">97.9%</td><td class="hi">97.9%</td><td class="lo">97.2%</td></tr>
<tr><td>训练方案生成</td><td>96.6%</td><td>97.8%</td><td class="hi">98.9%</td></tr>
</tbody></table></div>
<p class="cap">表 3：三代模型客观评测结果（原文表）。</p>
<ul class="bullets">
<li><b>训练方案生成</b>继续提升，由 97.8% 升至 98.9%。</li>
<li><b>数据分析</b>由 97.9% 降至 97.2%。</li>
<li><b>知识问答</b>回退最明显，由 100.0% 降至 97.4%。</li>
</ul>
<p class="lead" style="margin-top:14px">尽管客观准确率在绝对水平上仍然很高，但这一下降值得关注——它与开放题表现的大幅提升同时发生，综合分无法完整呈现这种分化。</p>

<h3 class="sub">3.2 多选题是回退信号</h3>
<p class="lead">进一步查看客观题目可发现，多选题是需要特别关注的区域。多选题总体表现由 Qwen-3.8-Max 的 97.5% 降至 Qwen-4-Max 的 96.4%；其中多选知识问答由满分 100.0% 降至 97.4%。</p>
<p class="lead">与开放题不同，多选题要求模型识别出完整的正确答案集合；在精确匹配评分下，漏选一个正确选项或多选一个错误选项都可能导致失分。当题目、参考答案与评分规则保持不变时，客观评测较少受评分判断差异的影响，因此这次下降可作为一项独立的回退信号。</p>
<p class="lead">但根本成因仍属开放问题，需要逐样本分析才能区分：事实性知识错误、相近专业概念混淆、未能识别全部正确选项、多选了错误选项，或指令遵循与输出格式错误。<b>当前结果只确立了客观表现的下降，并未确立是哪一种机制导致了下降。</b></p>

<h3 class="sub">3.3 开放题答得更好，不等于知识更准</h3>
<p class="lead">开放题与客观表现之间的对比很有信息量。三代中：</p>
<div class="formula">开放题得分：<b>80.6 → 86.8 → 93.3</b><br>客观准确率：<b>98.1 → 98.4 → 97.7</b></div>
<p class="lead">在最新一代中，开放题知识问答为 96.9，客观知识问答为 97.4%。两种评测形式衡量的是相关但不同的能力：开放题评估综合了知识应用、专业推理、解释质量、情境相关性、安全性与实际有用性；客观评测则在标准化评分规则下，更直接地检验模型能否识别正确答案或完整答案集合。</p>
<p class="lead">因此，开放题回答质量的提升，可以与客观答案准确率的下降并存。需要强调的是：这些发现<b>并未证明</b>表达能力的提升以知识为代价，也<b>未确立</b>两种趋势之间存在因果关系。它们所证明的是，模型被测得的能力演化并不均衡。</p>
<div class="warn">更高质量的回答本身，<b>并不能作为客观知识准确率同步提升的证据</b>。在运动健康这类专业领域，模型必须同时具备准确知识与有效的现实应用能力。</div>
</section>

<section class="sec">
<div class="sh"><span class="ix">04</span><h2>对模型研发的启示</h2><span class="en">IMPLICATIONS</span></div>
<p class="lead">Qwen-4-Max 在被测运动健康能力上是显著进步。其表现也凸显出两个超出该系列范围的问题：如何跨代保护专项专业能力，以及如何避免开放题提升掩盖客观表现的回退。</p>

<h3 class="sub">4.1 防止专业能力回退</h3>
<p class="lead">四项核心专业维度的恢复是积极结果，但上一代出现的下降说明：即便综合表现提升，领域能力仍可能减弱。一次成功的恢复，并不代表这些能力在未来版本中会保持稳定。</p>
<p class="lead">对模型研发者，两个问题尤其相关：<b>此前的回退是否已被充分刻画</b>——需要识别受影响的情境、题型与失败模式；<b>专业能力是否有专门的回归测试保护</b>——覆盖专业准确度、数据核验、分析推理与专业边界的固定评测集，有助于在部署前发现回退。原文建议将这几项核心维度纳入发布前评估，设定回退阈值，并在出现有意义的下滑时追加评审。</p>

<h3 class="sub">4.2 独立评估客观知识准确率</h3>
<p class="lead">知识问答的客观准确率下降说明：客观准确率应作为独立的评估目标。即便综合分与开放题质量都在提升，标准化知识题目仍能揭示否则会被掩盖的弱点。原文对后续迭代的建议包括：</p>
<ul class="bullets">
<li>将客观问答与多选题准确率，与综合基准分数分开监测。</li>
<li>对「此前答对、现在答错」的题目做针对性错误分析。</li>
<li>区分事实性错误与推理、选项选择、指令遵循、格式错误。</li>
<li>在必要时重复评测，以判断所观察回退的稳定性与可复现性。</li>
</ul>
<p class="note">这些做法有助于判断观察到的下降是稳定的能力回退，还是较为局限的评测特定问题。</p>

<h3 class="sub">4.3 超越综合基准</h3>
<p class="lead">综合分是模型表现的有用摘要，但无法完整刻画单项能力如何演化。Qwen-Max 系列清楚地说明了这一局限：Qwen-3.8-Max 整体提升的同时若干核心专业维度减弱；Qwen-4-Max 随后恢复这些能力、刷新系列高点并显著减少低分回答，但同期客观知识准确率下降。</p>
<p class="lead">一个足够有信息量的评估框架，必须回答的不只是「模型是否变强了」，还要回答：哪些能力提升了、哪些保持稳定、哪些出现回退，以及这些变化在现实应用中是否重要。这正是细粒度、领域专属评估的价值所在。</p>
</section>

<section class="sec">
<div class="sh"><span class="ix">05</span><h2>结论</h2><span class="en">CONCLUSION</span></div>
<p class="lead">在三代 Qwen-Max 中，Qwen-4-Max 的综合运动健康表现最强。其最重要的成果是领域专业深度的恢复——尤其是数据核验、专业准确度、数据分析与分析推理；结合安全性、任务表现与回答一致性的提升，这些结果代表被测能力的一次实质性进步。</p>
<p class="lead">但客观知识准确率同期下降也表明：模型改进并非均匀发生。本报告的核心结论不只是「Qwen-4-Max 是更强的模型」，而是：</p>
<div class="callout"><b>有意义的模型进展，既需要发展新能力，也需要保住已有能力。</b>对于旨在提供专业运动健康指导的 AI 系统，回答质量的提升必须伴随可靠的知识、有科学依据的推理，以及持续稳定的安全表现。MOVEBENCH 的目标是让这些能力变化可被测量，帮助模型研发者从综合分走向更有针对性、更可靠的改进。</div>
</section>

<section class="sec">
<div class="sh"><span class="ix">06</span><h2>关于 MOVEBENCH</h2><span class="en">ABOUT</span></div>
<p class="lead">MOVEBENCH 是一套科学评估基准，用于衡量 AI 在真实运动健康场景中的能力。由 Keep 团队开发，评估 AI 系统能否理解用户目标、身体条件与实际约束，并给出专业、安全、个性化且可执行的回答。其目标是识别能力缺口、推动模型改进，使 AI 朝着知识可靠、值得信任的运动健康教练方向发展。</p>
<p class="note">原文图「MOVEBENCH evaluation framework」为评估框架示意图；链接见参考资料。</p>

<h3 class="sub">评估任务</h3>
<div class="tblwrap"><table>
<thead><tr><th>任务</th><th style="text-align:left">评估重点</th></tr></thead>
<tbody>
<tr><td>训练方案生成（PG）</td><td style="text-align:left">个性化训练计划、动作选择、负荷安排、进阶与恢复</td></tr>
<tr><td>数据分析（DA）</td><td style="text-align:left">运动数据解读、异常数据识别、情境推理与可执行建议</td></tr>
<tr><td>知识问答（QA）</td><td style="text-align:left">运动健康知识、科学准确性、错误认知纠正与专业边界</td></tr>
</tbody></table></div>

<h3 class="sub">基于评分细则的评估</h3>
<p class="lead">MOVEBENCH 的开放题采用细粒度评分细则评估。开放题评测集包含 <b>4,622 条评分项</b>，覆盖应被奖励或扣分的具体行为，包括必要信息、专业原则、风险识别与应避免的错误认知。评分框架由三个互补层面组成：</p>
<ul class="bullets">
<li><b>安全（Safety）——是否安全？</b>回答是否识别相关风险、尊重禁忌症、避免可能造成伤害的指导。</li>
<li><b>专业（Professional）——是否科学？</b>事实准确性、运动科学专业性、分析推理与个体化适用性。</li>
<li><b>体验（Experience）——是否有用？</b>清晰度、实际有用性、与用户意图的一致程度，以及是否回应了用户的真实需求。</li>
</ul>
<p class="note">该框架使 MOVEBENCH 不仅能评估回答的整体质量，也能评估构成其优缺点的具体能力。</p>

<h3 class="sub">评估说明与边界</h3>
<ul class="bullets">
<li>本报告结果描述的是模型在 MOVEBENCH 评测集上的表现，<b>不应被理解为对被测模型全部能力的全面评估</b>。</li>
<li>维度级得分变化是描述性的；要确立单项回退的稳定性、统计显著性与成因，仍需重复评测与逐样本分析。</li>
<li>展示分数经过四舍五入，按展示值计算差值时可能出现微小出入。</li>
</ul>

<h3 class="sub">开源资源</h3>
<div class="refbox">
<h3>原始报告与资源</h3>
<ul>
<li><b>原文报告（Hugging Face）</b>：<a href="https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r">MOVEBENCH Report #2: Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips</a>，Yitong Li，2026-11-19</li>
<li><b>论文</b>：<a href="https://arxiv.org/abs/2610.26185">MOVEBENCH on arXiv</a></li>
<li><b>基准数据集</b>：<a href="https://huggingface.co/datasets/KeepaceAI/MoveBench">MOVEBENCH on Hugging Face</a></li>
<li><b>评分细则</b>：<a href="https://huggingface.co/datasets/KeepaceAI/MoveBench-Rubrics">MOVEBENCH-Rubrics on Hugging Face</a></li>
<li><b>组织主页</b>：<a href="https://huggingface.co/KeepaceAI">KeepaceAI</a></li>
<li><b>联系邮箱</b>：<a href="mailto:benchmarkcontact@keep.com">benchmarkcontact@keep.com</a></li>
</ul>
</div>
<!-- [待确认：以上外链需确认可在官网公开跳转；原文 8 张图表图片未内嵌（避免跨站热链失效），如需配图请从原文获取并上传至媒体库后插入。] -->
<p class="meta">来源：MOVEBENCH Report #2（Hugging Face，2026-11-19）。本正文为整理稿，数值与口径均引自原文；作者、审阅者与官网发布日期待确认。</p>
</section>

</div></div>
{{< /rawhtml >}}
