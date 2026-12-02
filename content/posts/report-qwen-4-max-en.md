---
build:
  list: never  # 英文版不进列表，只从中文版顶部的 English Version 链接进入
title: "[Report]Qwen-4-Max"
date: "2026-11-26T04:20:43+00:00"
lastmod: "2026-11-26T04:21:18+00:00"
categories: ["uncategorized"]
summary: "Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips A three-generation analysis of… "
---
Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips

*A three-generation analysis of sport and health capabilities across the Qwen-Max series.*

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#key-findings)Key Findings

Qwen-4-Max delivers a substantial upgrade in sport and health capabilities, restoring the professional depth that weakened in its predecessor while achieving the highest overall performance in the Qwen-Max series. However, beneath these improvements lies a countertrend that deserves attention: objective knowledge accuracy has declined.

Our evaluation of Qwen-3-Max, Qwen-3.8-Max, and Qwen-4-Max reveals four key findings:

- **A stronger and more consistent model.** Qwen-4-Max achieves a series-high overall score of **95.0%**, while open-ended performance rises from 80.6 to 93.3 across three generations. The proportion of low-scoring responses falls from 13.0% to just **0.6%**.
- **Professional depth is restored.** Four core professional capabilities that declined or stagnated in Qwen-3.8-Max — professional accuracy, data analysis quality, professional boundaries, and analytical reasoning — recover to new series highs.
- **Objective knowledge accuracy slips.** Despite substantial improvements in open-ended responses, objective accuracy declines for the first time in the series. The most pronounced regression occurs in multiple-select knowledge QA, falling from 100.0% to **97.4%**.
- **Aggregate scores alone are insufficient.** The divergence between open-ended performance and objective accuracy highlights the importance of fine-grained capability evaluation and continuous regression testing.

Together, these findings illustrate why evaluating a model’s progress requires more than tracking its aggregate benchmark score.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#1-overall-performance-a-stronger-and-more-consistent-model)1. Overall Performance: A Stronger and More Consistent Model

Across three generations, the Qwen-Max series demonstrates consistent improvement in overall sport and health capabilities. Qwen-4-Max represents the strongest version evaluated in the series, with improvements across all three task-level scores and all three aggregate evaluation tiers.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/wDJ_VG-JizeWWMedZ1wcv.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/wDJ_VG-JizeWWMedZ1wcv.png" alt="Overall performance and capability trajectories across the Qwen-Max series" >}}

*Figure 1. Overall performance, task-level scores, and evaluation-tier trajectories across three generations of the Qwen-Max series.*

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#11-raising-the-performance-floor)1.1 Raising the Performance Floor

| Metric | Qwen-3-Max | Qwen-3.8-Max | Qwen-4-Max |
| --- | --- | --- | --- |
| Overall score | 87.3% | 91.2% | **95.0%** |
| Open-ended score | 80.6% | 86.8% | **93.3%** |
| Objective accuracy | 98.1% | **98.4%** | 97.7% |
| Perfect-score rate | **21.6%** | 10.8% | **21.6%** |
| Low-score rate | 13.0% | 3.2% | **0.6%** |

The improvement is particularly notable in the distribution of open-ended response scores.

- **Consistent aggregate improvement.** The overall score rises from 87.3% to 95.0%, while the open-ended score increases by 12.7 percentage points across three generations.
- **A substantially higher performance floor.** The low-score rate decreases from 13.0% to 0.6%, indicating that substantially fewer responses fall into the benchmark’s low-scoring category.
- **Recovery of high-quality responses.** The perfect-score rate rebounds from 10.8% in Qwen-3.8-Max to 21.6% in Qwen-4-Max, returning to the level achieved by Qwen-3-Max.

Qwen-4-Max therefore improves both ends of the performance distribution: it reduces low-scoring responses while recovering the proportion of responses that satisfy all applicable evaluation criteria.

This improvement in consistency is particularly relevant to sport and health applications, where an unreliable response may undermine the value of otherwise strong average performance.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#12-improvements-across-all-three-tasks)1.2 Improvements Across All Three Tasks

MOVEBENCH evaluates three core sport and health tasks:

- **Plan Generation (PG):** Generating personalized training plans that account for users’ goals, fitness levels, physical limitations, available equipment, and practical constraints.
- **Data Analysis (DA):** Interpreting exercise records, identifying meaningful patterns, and providing evidence-based recommendations.
- **Knowledge Question Answering (QA):** Answering sport and health questions accurately, correcting misconceptions, and recognizing professional boundaries.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/5DajY8X-DfqqohOtt3Z1Q.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/5DajY8X-DfqqohOtt3Z1Q.png" alt="Task-level performance comparison across the Qwen-Max series" >}}

*Figure 2. Performance across the three MOVEBENCH evaluation tasks.*

All three tasks show consistent improvement across the series, although the magnitude and timing of these improvements differ.

**Plan Generation records the largest cumulative gain.** Its score increases from 80.4 to 91.9, an improvement of 11.5 points. This represents approximately half of the combined improvement across the three tasks and addresses what was previously the weakest task in the series.

**Data Analysis records the largest gain in the latest iteration.** Qwen-4-Max improves from 91.8 to 95.9, a gain of 4.1 points over Qwen-3.8-Max. This improvement is particularly relevant to applications that require models to interpret exercise data and translate observations into actionable recommendations.

**Knowledge Question Answering remains the highest-scoring task.** Its combined score reaches 97.0, reflecting strong performance across the evaluated knowledge tasks. However, as discussed later, this aggregate result conceals a decline within the objective evaluation set.

Beyond individual improvements, the gap between the strongest and weakest tasks narrows from 10.2 to 5.1 points.

The series is therefore becoming not only more capable, but also more balanced across different types of sport and health tasks.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#13-safety-professionalism-and-experience-improve-together)1.3 Safety, Professionalism, and Experience Improve Together

MOVEBENCH evaluates open-ended responses across three complementary tiers: Safety, Professional, and Experience.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/HyXHhtvzqgcdjjXwo9zZ4.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/HyXHhtvzqgcdjjXwo9zZ4.png" alt="Safety, Professional, and Experience tier performance" >}}

*Figure 3. Performance across the three MOVEBENCH evaluation tiers.*

All three aggregate tier scores improve across successive generations.

- **Safety records the largest cumulative improvement**, rising from 78.3 to 95.3 (+17.0 points). What was initially the weakest evaluation tier becomes the highest-scoring tier in Qwen-4-Max.
- **Professional performance increases from 82.3 to 92.9**, with a particularly strong improvement of 7.2 points in the latest iteration.
- **Experience improves from 74.1 to 88.6**, reflecting stronger overall performance in the usefulness and delivery of responses.

These results establish a positive overall trajectory. However, aggregate improvements across tasks and tiers do not explain which specific capabilities have changed or whether any individual capabilities have regressed.

To understand the most important changes in Qwen-4-Max, we need to examine its professional capabilities at a finer level.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#2-the-main-finding-professional-depth-is-restored)2. The Main Finding: Professional Depth Is Restored

The most notable improvement in Qwen-4-Max is not simply its higher aggregate score. It is the recovery of domain-specific professional capabilities that weakened or stagnated in the previous generation.

In sport and health applications, professional depth extends beyond factual knowledge. A model must also be able to verify user data, reach scientifically grounded conclusions, recognize the limits of its expertise, and reason through complex scenarios.

These capabilities reveal a more nuanced trajectory across the Qwen-Max series.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#21-a-v-shaped-recovery-across-core-professional-dimensions)2.1 A V-Shaped Recovery Across Core Professional Dimensions

Four core professional dimensions exhibit a recovery pattern that is largely invisible at the aggregate level.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/nz8Yy94U1RrKjsfM3cLY4.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/nz8Yy94U1RrKjsfM3cLY4.png" alt="Recovery of core professional capabilities across three Qwen-Max generations" >}}

*Figure 4. Three-generation trajectories of four core professional capabilities on the open-ended evaluation set.*

| Professional dimension | Qwen-3-Max | Qwen-3.8-Max | Qwen-4-Max |
| --- | --- | --- | --- |
| Professional accuracy | 86.9 | 79.5 | **90.3** |
| Data analysis quality | 88.4 | 84.9 | **94.2** |
| Professional boundaries | 91.2 | 89.9 | **97.4** |
| Analytical reasoning quality | 92.2 | 92.0 | **98.2** |

Qwen-3.8-Max achieved a higher aggregate score than Qwen-3-Max. Nevertheless, three of these professional dimensions declined, while analytical reasoning remained essentially unchanged.

The most pronounced regression occurred in professional accuracy, which fell from 86.9 to 79.5 — a decline of 7.4 points despite improvement in overall model performance.

Qwen-4-Max reverses this pattern. All four professional dimensions recover and exceed their previous series highs.

**This is more than a general performance improvement: Qwen-4-Max restores specific professional capabilities that were previously weakened.**

The result also demonstrates why aggregate scores can be misleading. An apparently successful model upgrade may conceal regressions in capabilities that are particularly important to domain-specific applications.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#22-data-verification-emerges-as-the-largest-improvement)2.2 Data Verification Emerges as the Largest Improvement

Beyond the recovery of previously weakened capabilities, Qwen-4-Max demonstrates substantial improvement in one of the series’ historically weakest dimensions: proactive data verification.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/0JGgpL-pz7Dv4aN8olPCq.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/0JGgpL-pz7Dv4aN8olPCq.png" alt="Professional dimensions with the largest performance improvements" >}}

*Figure 5. Professional capabilities with improvements exceeding the aggregate open-ended score gain.*

Data verification evaluates whether a model can identify potentially abnormal, inconsistent, or unreliable user data before drawing conclusions or providing recommendations.

This capability is particularly important in sport and health scenarios. Exercise records and wearable-device measurements may contain inaccuracies, missing information, or values that require additional context. Treating every input as reliable may lead to inappropriate conclusions.

The data verification score increases from 61.6 in Qwen-3-Max to 69.8 in Qwen-3.8-Max, before reaching 88.5 in Qwen-4-Max.

This is the largest individual dimension-level improvement in the latest iteration.

Two related professional dimensions also improve substantially:

- **Professional accuracy:** 79.5 → 90.3.
- **Data analysis quality:** 84.9 → 94.2.

Together, these results indicate stronger evaluated performance in verifying information, interpreting data, and producing professionally grounded conclusions.

Rather than simply improving the delivery of its responses, Qwen-4-Max shows measurable gains in several capabilities that underpin scientifically sound sport and health guidance.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#23-beyond-aggregate-gains-which-capabilities-improved-most)2.3 Beyond Aggregate Gains: Which Capabilities Improved Most?

To distinguish particularly strong improvements from those accompanying the overall increase, we examine dimension-level changes relative to the aggregate open-ended score gain.

Between Qwen-3.8-Max and Qwen-4-Max, the aggregate open-ended score increases by 6.5 points.

We define the relative improvement of an individual dimension as:

**Relative Δ = Dimension-level score change − Aggregate open-ended score change**

A positive relative change indicates that a dimension improved more than the aggregate open-ended score. A negative relative change indicates that its improvement was smaller than the aggregate gain, rather than necessarily indicating a regression.

Under this comparison, data verification, professional accuracy, and data analysis quality emerge as the strongest positive contributors in relative terms.

Other dimensions, including structured delivery, professional boundaries, analytical reasoning, risk identification, and actionability, also improve.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/kf3OEFVZO6Jn7JBgYDYSt.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/kf3OEFVZO6Jn7JBgYDYSt.png" alt="Additional capability dimensions and their absolute and relative score changes" >}}

*Figure 6. Additional dimension-level changes between Qwen-3.8-Max and Qwen-4-Max.*

Many of these dimensions already achieve high absolute scores. Their comparatively smaller gains should therefore not be interpreted as evidence of declining capability.

There are, however, two open-ended dimensions that show small absolute decreases:

- **Comprehensibility:** 98.4 → 97.4.
- **Plan design safety:** 90.0 → 89.7.

Although both changes are relatively small, they remain relevant to regression monitoring, particularly given the importance of training safety in real-world applications.

The dimension-level results reveal that Qwen-4-Max’s improvement is broad but not uniform. Its strongest gains are concentrated in professional and data-related capabilities, while some individual dimensions still warrant continued attention.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#3-the-countertrend-objective-knowledge-accuracy-declines)3. The Countertrend: Objective Knowledge Accuracy Declines

While Qwen-4-Max demonstrates substantial improvements in open-ended tasks, the objective evaluation set reveals a different trajectory.

For the first time across the three evaluated generations, objective accuracy declines.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#31-the-first-decline-in-objective-accuracy)3.1 The First Decline in Objective Accuracy

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/-tP5eWYetKkPRucS1JOpg.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/-tP5eWYetKkPRucS1JOpg.png" alt="Objective evaluation performance across the Qwen-Max series" >}}

*Figure 7. Objective evaluation results across three generations of the Qwen-Max series.*

| Objective metric | Qwen-3-Max | Qwen-3.8-Max | Qwen-4-Max |
| --- | --- | --- | --- |
| Overall accuracy | 98.1% | **98.4%** | 97.7% |
| Knowledge QA | **100.0%** | **100.0%** | 97.4% |
| Data Analysis | **97.9%** | **97.9%** | 97.2% |
| Plan Generation | 96.6% | 97.8% | **98.9%** |

The changes are uneven across tasks.

- **Plan Generation** continues to improve, increasing from 97.8% to 98.9%.
- **Data Analysis** declines from 97.9% to 97.2%.
- **Knowledge QA** records the most pronounced regression, decreasing from 100.0% to 97.4%.

Although objective accuracy remains high in absolute terms, this decline is important because it occurs alongside substantial improvement in open-ended performance.

The aggregate score does not fully capture this divergence.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#32-multiple-select-qa-as-a-regression-signal)3.2 Multiple-Select QA as a Regression Signal

A closer examination of objective questions identifies multiple-select tasks as an area requiring particular attention.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/UB9NlRIOgrvkIwmH_mQFR.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/UB9NlRIOgrvkIwmH_mQFR.png" alt="Objective accuracy changes and multiple-select performance" >}}

*Figure 8. Objective accuracy and multiple-select performance across the Qwen-Max series.*

Overall multiple-select performance falls from 97.5% in Qwen-3.8-Max to 96.4% in Qwen-4-Max.

More notably, multiple-select knowledge QA falls from a perfect score of 100.0% to 97.4%.

Unlike open-ended questions, multiple-select tasks require the model to identify the complete set of correct answers. Omitting a correct option or selecting an incorrect one can result in a lost point under exact-match evaluation.

When questions, reference answers, and scoring rules are held constant, objective evaluation is less affected by variation in rubric-based judgment. This makes the observed decline a useful independent regression signal.

However, the underlying cause remains an open question. Further sample-level analysis is needed to distinguish between:

- Factual knowledge errors.
- Confusion between related professional concepts.
- Failure to identify all correct options.
- Selection of additional incorrect options.
- Instruction-following or output-format errors.

The current results establish an observed decline in objective performance, but they do not establish which underlying mechanism is responsible.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#33-better-open-ended-answers-do-not-necessarily-mean-better-knowledge-accuracy)3.3 Better Open-Ended Answers Do Not Necessarily Mean Better Knowledge Accuracy

The contrast between open-ended and objective performance is particularly revealing.

Across three generations:

**Open-ended score:** 80.6 → 86.8 → **93.3**

**Objective accuracy:** 98.1 → 98.4 → **97.7**

Within the latest iteration, open-ended knowledge QA reaches 96.9, while objective knowledge QA declines to 97.4%.

These two evaluation formats measure related but distinct capabilities.

Open-ended evaluation captures a combination of knowledge application, professional reasoning, explanation quality, contextual relevance, safety, and practical usefulness.

Objective evaluation more directly measures whether the model can identify the correct answer or complete set of correct answers under a standardized scoring rule.

As a result, improvements in open-ended response quality can coexist with declines in objective answer accuracy.

Importantly, these findings do not demonstrate that improvements in expression have come at the expense of knowledge, nor do they establish a causal relationship between the two trends.

What they do demonstrate is that the model’s measured capabilities have evolved unevenly.

**A higher-quality response is not, by itself, evidence of a corresponding improvement in objective knowledge accuracy.**

This distinction is particularly important in professional domains such as sport and health, where models must combine accurate knowledge with effective real-world application.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#4-implications-for-model-development)4. Implications for Model Development

Qwen-4-Max represents a substantial improvement in evaluated sport and health capabilities. Its performance also highlights two challenges that extend beyond the Qwen-Max series: preserving specialized professional capabilities across model generations and ensuring that improvements in open-ended responses do not obscure objective performance regressions.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#41-protecting-professional-capabilities-against-regression)4.1 Protecting Professional Capabilities Against Regression

The recovery of four core professional dimensions is a positive outcome. Nevertheless, the earlier decline observed in Qwen-3.8-Max illustrates how domain-specific capabilities may weaken even when aggregate performance improves.

A single successful recovery does not establish that these capabilities will remain stable in future iterations.

For model developers, two questions are particularly relevant:

**Has the previous regression been sufficiently characterized?**

Identifying the affected scenarios, question types, and failure patterns is necessary to understand where professional capabilities became less reliable.

**Are professional capabilities protected by dedicated regression tests?**

A fixed evaluation set covering professional accuracy, data verification, analytical reasoning, and professional boundaries could help identify regressions before deployment.

We recommend incorporating these core dimensions into pre-release evaluation, with defined regression thresholds and additional review when meaningful declines are observed.

Professional capability should be treated not only as a performance target, but also as a capability that needs to be maintained across successive model releases.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#42-evaluating-objective-knowledge-accuracy-independently)4.2 Evaluating Objective Knowledge Accuracy Independently

The decline in objective knowledge QA demonstrates why objective accuracy should remain an independent evaluation target.

Even when aggregate scores and open-ended response quality improve, standardized knowledge questions can reveal weaknesses that would otherwise remain hidden.

For subsequent model iterations, we recommend:

- Monitoring objective QA and multiple-select accuracy separately from aggregate benchmark scores.
- Conducting targeted error analysis on previously correct questions that become incorrect.
- Distinguishing factual errors from reasoning, option-selection, instruction-following, and formatting failures.
- Repeating evaluations where necessary to assess the stability and reproducibility of observed regressions.

These practices can help determine whether the observed decline reflects a stable capability regression or a more limited evaluation-specific issue.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#43-moving-beyond-aggregate-benchmarks)4.3 Moving Beyond Aggregate Benchmarks

Aggregate scores provide a useful summary of model performance, but they cannot fully characterize how individual capabilities evolve.

The Qwen-Max series illustrates this limitation particularly clearly.

Qwen-3.8-Max improved overall while several core professional dimensions weakened. Qwen-4-Max subsequently restored those capabilities, achieved new series highs, and substantially reduced low-scoring responses. At the same time, objective knowledge accuracy declined.

A sufficiently informative evaluation framework must therefore answer more than whether a model has improved.

It must also identify which capabilities improved, which capabilities remained stable, which capabilities regressed, and whether these changes matter in real-world applications.

This is where fine-grained, domain-specific evaluation becomes valuable.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#conclusion)Conclusion

Qwen-4-Max delivers the strongest overall sport and health performance among the three evaluated Qwen-Max generations.

Its most important achievement is the recovery of domain-specific professional depth, particularly in data verification, professional accuracy, data analysis, and analytical reasoning. Combined with improvements in safety, task-level performance, and response consistency, these results represent a substantial step forward in the evaluated capabilities.

However, the simultaneous decline in objective knowledge accuracy demonstrates that model improvement is not necessarily uniform.

The central takeaway from this evaluation is therefore not simply that Qwen-4-Max is a stronger model.

**It is that meaningful model progress requires both the development of new capabilities and the preservation of existing ones.**

For AI systems intended to provide professional sport and health guidance, improvements in response quality must be accompanied by reliable knowledge, scientifically grounded reasoning, and sustained safety performance.

MOVEBENCH aims to make these capability changes measurable, helping model developers move beyond aggregate scores toward more targeted and reliable improvements.

---

## [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#about-movebench)About MOVEBENCH

MOVEBENCH is a scientific evaluation benchmark designed to assess AI capabilities in real-world sport and health scenarios.

Developed by the Keep team, it evaluates whether AI systems can understand users’ goals, physical conditions, and practical constraints, and provide responses that are professional, safe, personalized, and actionable.

Its objective is to identify capability gaps, drive model improvement, and advance AI toward becoming a knowledgeable and trustworthy sport and health coach.

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/8g87YrnhiqOpi8Krs7BAu.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/8g87YrnhiqOpi8Krs7BAu.png" alt="MOVEBENCH evaluation framework" >}}

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#evaluation-tasks)Evaluation Tasks

MOVEBENCH evaluates three core capabilities:

| Task | Evaluation Focus |
| --- | --- |
| **Plan Generation (PG)** | Personalized training plans, exercise selection, workload arrangement, progression, and recovery |
| **Data Analysis (DA)** | Exercise data interpretation, abnormal data identification, contextual reasoning, and actionable recommendations |
| **Knowledge Question Answering (QA)** | Sport and health knowledge, scientific accuracy, misconception correction, and professional boundaries |

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#rubric-based-evaluation)Rubric-Based Evaluation

Open-ended questions in MOVEBENCH are evaluated using fine-grained rubrics.

The open-ended evaluation set contains **4,622 rubric items**, covering specific behaviors that should be rewarded or penalized. These include essential information, professional principles, risk identification, and misconceptions that should be avoided.

The rubric framework organizes evaluation into three complementary tiers:

- **Safety — Is it safe?** Evaluates whether a response identifies relevant risks, respects contraindications, and avoids potentially harmful guidance.
- **Professional — Is it scientifically sound?** Evaluates factual accuracy, sport-science expertise, analytical reasoning, and individualized applicability.
- **Experience — Is it helpful?** Evaluates clarity, practical usefulness, alignment with user intent, and whether the response addresses the user’s actual needs.

This framework enables MOVEBENCH to evaluate not only the overall quality of a response, but also the specific capabilities that contribute to its strengths and weaknesses.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#evaluation-notes)Evaluation Notes

The findings presented in this report describe model performance on the MOVEBENCH evaluation sets. They should not be interpreted as a comprehensive assessment of every capability of the evaluated models.

Dimension-level score changes are descriptive. Further repeated evaluations and sample-level analysis are needed to establish the stability, statistical significance, and underlying causes of individual regressions.

Displayed scores are rounded and minor discrepancies may occur when calculating differences from the reported values.

### [](https://huggingface.co/blog/KeepaceAI/movebench-report-2-qwen-4-max-professional-depth-r#open-source-resources)Open-Source Resources

We welcome researchers, model developers, and the broader AI community to explore MOVEBENCH and contribute to the advancement of reliable sport and health AI.

- **Paper:** [MOVEBENCH on arXiv](https://arxiv.org/abs/2610.26185)
- **Benchmark Dataset:** [MOVEBENCH on Hugging Face](https://huggingface.co/datasets/KeepaceAI/MoveBench)
- **Evaluation Rubrics:** [MOVEBENCH-Rubrics on Hugging Face](https://huggingface.co/datasets/KeepaceAI/MoveBench-Rubrics)
- **Organization:** [KeepaceAI](https://huggingface.co/KeepaceAI)

For model evaluation, research collaboration, or further information, please contact us at **[benchmarkcontact@keep.com](mailto:benchmarkcontact@keep.com)**.
