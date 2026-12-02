---
build:
  list: never  # 英文版不进列表，只从中文版顶部的 English Version 链接进入
title: "[Report]Doubao Seed 2.1-Pro"
date: "2026-11-26T05:35:35+00:00"
lastmod: "2026-11-26T05:35:35+00:00"
categories: ["uncategorized"]
summary: "Background: What the Official Release Notes Say Before turning to the results,… "
---
Background: What the Official Release Notes Say

Before turning to the results, it is worth asking what the developer itself says changed on their official release notes.

| Area | doubao-seed-2.0-pro | doubao-seed-2.1-pro |
| --- | --- | --- |
| **Health-specific updates** | None disclosed. Time-series and motion perception gains are general multimodal capabilities. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh) | None disclosed. The 0915 version stresses evidence tracing, source authority, data verification, and honest statements of uncertainty and limits. This helps health-information reliability indirectly. [source](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-1-pro) |
| **Data interpretation and research support** | Major multimodal upgrade, strongest in visual reasoning and perception (SOTA on MathVision). Handles images, charts, documents, and video. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh) | Better image, video, and visual reasoning (40% faster on image and video tasks). Adds evidence tracing, source-recency judgment, and data verification for more reliable analysis. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh#202610) |
| **Explanation and interaction** | Flagship general-purpose model for complex reasoning and long-chain tasks in the agent era. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh) | Positioned as “production-grade”: stronger planning, long-chain execution, and error repair. Fewer premature endings and less rework. [source](https://ark.volcengine.com/region:cn-beijing/model/detail?name=doubao-seed-2-1-pro) |
| **Sports training capability** | No dedicated evaluation disclosed. Strong MotionBench results reflect general motion perception, not a sports-health result. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh) | No sports-specific data disclosed. Ranks first on the third-party MotionBench leaderboard (74.90%, evaluated 16 Nov 2026), ahead of 2.1 Turbo (74.80%). Presented only as general multimodal ability. [source](https://docs.volcengine.com/docs/ark/model-release-announcement?lang=zh#202610) |

Key Findings

Doubao 2.1-pro appears to be a comprehensive upgrade, but is in substance a “lopsided” one. The new version concentrates its gains on surface-level capabilities that are easy to optimize and easy to score: formatting and structure, safety safeguards, and proactive disclaimers and data verification. Improvements in these areas are striking (up to nearly +20 points). The cost falls on harder-to-optimize and more easily overlooked core capabilities. Data analysis, logical reasoning, and even basic comprehensibility regress in absolute terms despite a strong overall increase.

In short, the update does not yield a more broadly capable model but a reallocation of capability. Outputs are more polished, safer, and more liberal with disclaimers, yet the depth of professional analysis is weaker than in the previous generation.

1. Overview: Where Gains Occurred

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/Lg_6DHfB62DG9pf4YDM8a.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/Lg_6DHfB62DG9pf4YDM8a.png" alt="image" >}}

Both open-ended and objective scores increased, so this generation does not exhibit across-the-board regression. This differs fundamentally from the GPT series, and the “regression” framing should not be carried over.

The share of perfect-score items fell by roughly three-quarters, from 17% to 4%. The new version almost never achieves full marks, and response quality clusters around the middle. The decline in low-score items indicates a higher performance floor, but the “peak” high-quality responses have also disappeared. Performance is steadier but more mediocre.

2. By Task: Strong Gains in PG, Lagging in DA

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/H9IYXjsra7uu1w5VVv7ZK.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/H9IYXjsra7uu1w5VVv7ZK.png" alt="image" >}}

PG is the largest beneficiary. It gained 13.5 points and remains +5.9 after removing the overall upward shift, which suggests it was a deliberate optimization target. The previous version’s score of 69 was a clear weakness, which the new version raises to 82.5.

DA is the relative loser. Although it rose 3.9 points in absolute terms, it underperforms the overall trend by nearly 4 points. Against a backdrop of broad gains, it improved least, which suggests it was neglected.

3. By Tier: Safety and Experience Advance Together, Professionalism Lags

{{< figure src="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/kTvT_6k73ip0zfpQ-XH-9.png" link="https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/kTvT_6k73ip0zfpQ-XH-9.png" alt="image" >}}

All three tiers improved in absolute terms, but the Professional tier improved least and is the only one to underperform the overall trend. This is consistent with the dimension-level findings below: Doubao’s progress lies chiefly in “better user experience and greater safety,” with professional depth being the sacrificed side.

4. Dimension-Level Overview: Fourteen Capabilities, Three Outcomes

The 14 scoring dimensions are grouped into three categories by the nature of their change. Relative Δ denotes the change after removing the overall +7.6 aggregate gain.

① Genuine Improvement: absolute gain that also exceeds the overall trend ✅[![image](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/E1fVvqgge5qdArROKv_hp.png)](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/E1fVvqgge5qdArROKv_hp.png)

Improvements are concentrated in formatting and structure, data verification, and safety boundaries. Notably, the top two dimensions, structured delivery and data verification, were clear weaknesses in the prior version (56 and 55 points). The new version essentially fills in these low points. Such reinforcement of weak areas is the easiest route to score gains.

② Rising, but Below the Overall Trend: gains diluted in relative terms ⚠️[![image](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/L9dt8BpolPrZDuuOtbDae.png)](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/L9dt8BpolPrZDuuOtbDae.png)

These dimensions rose with the overall tide but by less than average. They do not appear to have been optimization priorities and were merely lifted along with the general improvement.

③ Absolute Regression: declining despite a strong overall rise ❌[![image](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/436s1zfJJ7M8QbI3acBs3.png)](https://cdn-uploads.huggingface.co/production/uploads/674ef4dfa120f3eb7a14ab74/436s1zfJJ7M8QbI3acBs3.png)

These three dimensions constitute the strongest evidence of regression. Even as the open-ended composite rose by 7.6 points, their absolute scores fell. Moving against the aggregate trend cannot be explained by changes in scoring strictness, and the conclusion holds without any additional assumptions.

5. Implications

Taken together, the structure indicates a clear optimization path for Doubao 2.1-pro: Weak areas were filled first. The previously weakest items, structured delivery (56), data verification (55), and the PG task (69), saw the largest gains. Remediating weaknesses offers the highest return on investment and yields immediate score improvements. Safety and experience were prioritized. The Safety tier was strengthened across the board (medical boundary recognition +13.9, risk identification +10.0), and the Experience tier (structure and formatting) improved sharply. The model has become more cautious, more orderly, and more inclined to include disclaimers.

Depth of professional analysis was sacrificed. The Professional tier is relatively weakest. At the dimension level, data analysis and logical reasoning regressed in absolute terms, and the DA task lagged. These are latent capabilities, where doing well is hard to notice and doing poorly rarely draws complaints, which is precisely why they are most easily neglected during optimization. Peak performance has vanished. With the perfect-score share cut by roughly three-quarters, the new version no longer produces “outstanding” responses. Quality is more uniform but also more mediocre.

The most important caution: What users can perceive directly (tidy formatting, safe answers) has improved, whereas what requires professional judgment to detect (rigor of analysis, soundness of reasoning) has deteriorated. An upgrade that “looks better but is shallower in substance” is more misleading than an outright across-the-board regression.

6. Reliability Notes

🟢 Objective-question findings are the most robust. They rely on exact matching against a single answer key and are unaffected by judge variation, so the gains can be taken at face value. Objective knowledge and selection ability have genuinely improved in this generation.

🟡 Open-ended regression findings rest on decisive evidence of absolute decline. The number of judges differed between versions (three for the old, two for the new), so absolute scores are not fully comparable. However, the observation that “the aggregate rose while certain dimensions fell in absolute terms” does not depend on any assumption about scoring calibration, and is therefore credible.

🟡 Baseline-adjusted relative Δ is intended only to characterize the shape of capability reallocation (which capabilities were emphasized and which were relatively sacrificed). It does not represent absolute performance levels.

The perfect-score share is sensitive to the number of judges and should be treated as a qualitative reference only; the magnitude of change should not be relied upon precisely.

8. Implications for Practical Use

Do not assume the newer version is better. If your use case emphasizes data analysis, logical reasoning, or thorough treatment of problems, 2.1-pro is not necessarily stronger than 2.0-pro, since these are precisely the areas of regression.

The new version is better suited to scenarios that prioritize clean formatting, safety compliance, and ease of use for general audiences. It is more cautious and better structured, and its fitness plan generation (PG) has improved markedly.

Before upgrading, conduct targeted regression testing on data interpretation (DA) and analytical reasoning. This is where 2.1-pro’s regression is clearest and most easily masked by surface-level improvements.
