# MoveBench

MoveBench 官方网站 [mb.keepace.ai](https://mb.keepace.ai/) 的源码仓库。

MoveBench 是专注于运动健康领域 AI 能力评估的科学评测体系，涵盖个性化课程训练方案、运动专业知识问答、运动数据解读三大核心场景。本站用于发布评测体系说明、评测榜单、评测报告与评测洞察，并受理评测申请。
## 2026-12 深紫主题改版

首页、评测体系、评测榜单、评测报告、评测洞察、评测申请，以及 2 篇评测报告、2 篇洞察文章和专家招募页，已改为 Keep 深紫 × 白主题。英文版页面与“参与专家”页暂时下线，原链接跳转到对应的中文页面。

- `design/*.dc.html`：设计稿源文件（与 Claude 画布中的画板一致）。
- `tools/mbpages/build.py`：把设计稿编译、预渲染为完整静态页面，输出到 `mbpages/`。需要 Python 3 和 Playwright（`pip install playwright && playwright install chromium`）。
- `static/mb/`：页面运行时 `dc-lite.js`（负责榜单切换、排序、搜索、目录跟随等交互）、自托管 Outfit 字体、厂商头像与文章配图。
- `layouts/home.html`、`layouts/mbraw.html`：用 `readFile` 原样输出 `mbpages/` 中的页面；对应的 `content/*.md` 只保留元数据，并通过 `layout: "mbraw"`、`mbpage` 指向页面文件。

修改设计稿后，在仓库根目录运行 `python3 tools/mbpages/build.py`，再提交 `design/` 与 `mbpages/` 的变化即可；CI 仍按原流程执行 `hugo --minify` 并部署到 GitHub Pages。
