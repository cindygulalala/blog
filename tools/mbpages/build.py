#!/usr/bin/env python3
"""把 design/*.dc.html 设计稿编译成可直接上线的静态页面，输出到 mbpages/。

用法（在仓库根目录）：
    python3 tools/mbpages/build.py

依赖：Python 3 + playwright（pip install playwright && playwright install chromium），
用于把页面预渲染成完整 HTML（利于搜索引擎与 AI 抓取），浏览器端再由 /mb/dc-lite.js 接管交互。

Hugo 通过 layouts/mbraw.html 与 layouts/home.html 用 readFile 原样输出 mbpages/ 下的文件。
"""
import json, re, sys, threading, functools, http.server, socketserver, tempfile, shutil, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DESIGN = ROOT / 'design'
OUT = ROOT / 'mbpages'
ASSETS = json.loads((ROOT / 'tools/mbpages/assets.json').read_text())

# 设计稿文件 -> (输出文件名, 线上路径, 描述)
PAGES = {
    'Home.dc.html': ('home.html', '/', '专注于运动健康领域 AI 能力评估的科学评测体系，涵盖训练方案生成、健康知识问答、数据解读三大核心场景。'),
    'Main.dc.html': ('framework.html', '/framework/', 'MOVEBENCH 源自 Keep 十余年的运动健康内容实践，为运动健康 AI 提供科学的评测基准与数据。'),
    'Leaderboard.dc.html': ('leaderboard.html', '/leaderboard/', 'MOVEBENCH 评测榜单：基座大模型运动能力综合得分，按任务主题、ESP 能力、题型与版本对比排名。'),
    'Reports.dc.html': ('reports.html', '/reports/', 'MOVEBENCH 评测报告：逐个模型、逐代版本拆解运动健康能力的变化。'),
    'Insights.dc.html': ('insights.html', '/insights/', 'MOVEBENCH 评测洞察：评测方法论、数据集构建与专家评审的一线实践。'),
    'Apply.dc.html': ('apply.html', '/apply/', '提交模型参与 MOVEBENCH 评测，或获取一份专属评分报告。'),
    'Post-Qwen.dc.html': ('post-report-qwen-4-max.html', '/posts/report-qwen-4-max/', 'MOVEBENCH Report #2：Qwen-4-Max 专业深度得到恢复，客观知识准确率下滑。'),
    'Post-Qwen-EN.dc.html': ('post-report-qwen-4-max-en.html', '/posts/report-qwen-4-max-en/', 'Qwen-4-Max — Professional Depth Restored, Knowledge Accuracy Slips. A three-generation analysis across the Qwen-Max series.'),
    'Post-Doubao.dc.html': ('post-report-doubao-seed-2-1.html', '/posts/report-doubao-seed-2-1/', 'Doubao Seed 2.1-Pro 相比 2.0-Pro 在运动健康上得到了什么，又放弃了什么。'),
    'Post-Doubao-EN.dc.html': ('post-report-doubao-seed-2-1-pro-en.html', '/posts/report-doubao-seed-2-1-pro-en/', 'In Sport and Health, what Doubao Seed 2.1-Pro gained, and what it gave up, compared with 2.0-Pro.'),
    'Post-Experts.dc.html': ('post-experts-in-evaluation.html', '/posts/experts-in-evaluation/', '在模型评测全流程中引入领域专家：题目校验、答案校验、Rubric 校验与 LLM Judge 校验的方法与指标。'),
    'Post-Built.dc.html': ('post-how-movebench-was-built.html', '/posts/how-movebench-was-built/', 'MoveBench 是怎么从 0 到 1 搭出来的：从「考知识」转向「考实践」。'),
    'Main-EN.dc.html': ('evaluation-framework.html', '/evaluation-framework/', 'MOVEBENCH Evaluation Framework: real-world data, domain expertise and multiple AI judges evaluate experience, safety and professional quality in sports and health AI.'),
    'Experts.dc.html': ('experts.html', '/experts/', 'MOVEBENCH 参与专家：参与评测数据集建设的运动训练、康复、营养与运动科学专家。'),
    'NotFound.dc.html': ('404.html', '/404.html', '页面不存在'),
    'Expert-Program.dc.html': ('post-expert-recruitment.html', '/posts/expert-recruitment/', '运动健康 AI 评测数据集共建计划：邀请专家参与评测题目的创建与审核。'),
}

MOBILE_CSS = """@media (max-width:640px){.mb header{position:static!important}.mb section{padding-left:12px!important;padding-right:12px!important}.mb section>div[style*="background"]{padding:36px 22px!important;border-radius:32px!important}.mb aside.toc{position:static!important;max-height:none!important;max-width:none!important}}"""

FONT_FACE = """@font-face{font-family:"Outfit";font-style:normal;font-weight:500 800;font-display:swap;src:url(/mb/fonts/outfit-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}"""


def rewrite(text):
    # 画板之间的链接 -> 线上路径（长名优先，避免 Post-Qwen 吃掉 Post-Qwen-EN）
    for src in sorted(PAGES, key=len, reverse=True):
        text = re.sub(r'(?<![\w-])' + re.escape(src), PAGES[src][1], text)
    # 画布上传的资源 -> 仓库内静态资源
    text = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: ASSETS[m.group(1)], text)
    # 脚本里拼接的资源（'/_blob/' + id）
    text = text.replace("'/_blob/' + ", '')
    text = re.sub(r"'([0-9a-f]{32})'", lambda m: "'" + ASSETS[m.group(1)] + "'" if m.group(1) in ASSETS else m.group(0), text)
    assert '/_blob/' not in text, 'unmapped /_blob/ reference'
    return text


def compile_page(src_name):
    src = (DESIGN / src_name).read_text(encoding='utf-8')
    lang = re.search(r'<html lang="([^"]+)"', src).group(1)
    title = re.search(r'<title>(.*?)</title>', src, re.S).group(1).strip()
    helmet = re.search(r'<helmet>(.*?)</helmet>', src, re.S).group(1)
    body = re.search(r'<x-dc>(.*?)</x-dc>', src, re.S).group(1)
    body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S)
    script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', src, re.S).group(1)
    # 不再从 Google 加载字体（国内访问不稳定）：拉丁数字用自托管 Outfit，中文用系统字体
    helmet = re.sub(r'<link[^>]*fonts\.googleapis\.com[^>]*>\s*', '', helmet)
    # sc-for / sc-if 换成 <template>，避免浏览器在表格里把未知标签挪走
    body = re.sub(r'<sc-(for|if)\b', r'<template sc-\1', body)
    body = re.sub(r'</sc-(for|if)>', '</template>', body)
    out_name, route, desc = PAGES[src_name]
    canonical = '' if route.endswith('.html') else f'<link rel="canonical" href="https://mb.keepace.ai{route}">'
    html = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canonical}
<link rel="icon" href="/uploads/2026/10/单色头像-方-150x150.png" sizes="32x32">
<link rel="icon" href="/uploads/2026/10/单色头像-方-300x300.png" sizes="192x192">
<style>{FONT_FACE}{MOBILE_CSS}</style>
{helmet.strip()}
</head>
<body>
<div id="mb-app"><!--PRERENDER--></div>
<template id="mb-tpl">{body}</template>
<script src="/mb/dc-lite.js"></script>
<script>
{script.strip()}
MBMount(Component, '#mb-tpl', '#mb-app');
</script>
</body>
</html>
'''
    return out_name, route, rewrite(html)


def prerender(pages):
    """在本地起一个静态服务器，用 Chromium 渲染每个页面，把首屏 DOM 写回 HTML。"""
    from playwright.sync_api import sync_playwright
    tmp = Path(tempfile.mkdtemp())
    shutil.copytree(ROOT / 'static', tmp, dirs_exist_ok=True)
    for name, route, html in pages:
        if route.endswith('.html'):
            (tmp / route.strip('/')).write_text(html, encoding='utf-8')
            continue
        d = tmp / route.strip('/')
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(html, encoding='utf-8')
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(tmp))
    with socketserver.TCPServer(('127.0.0.1', 0), handler) as httpd:
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        result = []
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={'width': 1440, 'height': 900})
            # 只做首次渲染，不跑 componentDidMount（滚动监听、动画触发留给真实浏览器）
            page.add_init_script('window.MB_PRERENDER = true;')
            for name, route, html in pages:
                page.goto(f'http://127.0.0.1:{port}{route}', wait_until='load')
                page.wait_for_function('document.querySelector("#mb-app").children.length > 0')
                inner = page.eval_on_selector('#mb-app', 'e => e.innerHTML')
                result.append((name, route, html.replace('<!--PRERENDER-->', inner, 1)))
            browser.close()
        httpd.shutdown()
    shutil.rmtree(tmp)
    return result


def main():
    OUT.mkdir(exist_ok=True)
    pages = [compile_page(n) for n in PAGES]
    if '--no-prerender' not in sys.argv:
        pages = prerender(pages)
    for name, route, html in pages:
        (OUT / name).write_text(html, encoding='utf-8')
        print(f'{route:45s} -> mbpages/{name} ({len(html) // 1024} KB)')


if __name__ == '__main__':
    main()
