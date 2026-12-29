"""从使用说明、规则、提示词和已生成图表构建自包含阅读页。"""
from pathlib import Path
import re
import subprocess

base = Path(__file__).resolve().parent


def render(name):
    text = (base / name).read_text()
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    body = subprocess.run(
        ["pandoc", "--from=gfm", "--to=html5"],
        input=text, text=True, check=True, capture_output=True,
    ).stdout
    svg = (base / "docs/diagrams/ignorance-trial-ownership.svg").read_text()
    svg = re.sub(r"<\?xml.*?\?>", "", svg)
    # 同一图在两份文档各出现一次，为内嵌副本的箭头定义分配独立 ID。
    for ident in re.findall(r'id="([^"]+)"', svg):
        scoped = Path(name).stem + "-" + ident
        svg = svg.replace(f'id="{ident}"', f'id="{scoped}"')
        svg = svg.replace(f'url(#{ident})', f'url(#{scoped})')
        svg = svg.replace(f'href="#{ident}"', f'href="#{scoped}"')
    return re.sub(r'<img[^>]+src="(?:docs/diagrams|references)/ignorance-trial-ownership.svg"[^>]*>',
                  lambda _: '<div class="diagram" role="img" aria-label="无知审判与领域流程的归属">' + svg + '</div>', body)


style = """
:root{color-scheme:light;--paper:#f7f5f0;--ink:#252b2b;--muted:#606d6a;--accent:#22685a;--line:#dedfd7}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:85px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.85 -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif}
header{max-width:1120px;margin:auto;padding:70px 38px 36px}.eyebrow{font-size:12px;letter-spacing:.15em;color:var(--accent);font-weight:700}
header h1{font-family:'Songti SC',serif;font-size:clamp(38px,7vw,70px);letter-spacing:.08em;line-height:1.2;margin:20px 0}
header p{color:var(--muted);max-width:690px}.pill{display:inline-block;padding:3px 12px;border:1px solid #bbcdc5;border-radius:30px;font-size:12px;color:var(--accent)}
nav{position:sticky;top:0;z-index:2;background:#f7f5f0f5;border-block:1px solid var(--line);padding:12px 24px;display:flex;justify-content:center;gap:25px;flex-wrap:wrap;font-size:14px}
a{color:var(--accent);text-underline-offset:4px}nav a{text-decoration:none}nav a:hover{text-decoration:underline}
main{max-width:1120px;margin:0 auto;padding:30px 38px 80px}.note{padding:22px 26px;border-left:4px solid var(--accent);background:#eaf0eb;margin-bottom:40px}
article{background:#fffefa;border:1px solid var(--line);border-radius:14px;padding:35px 48px;margin-bottom:45px;overflow-wrap:anywhere}
article>h1{font-size:28px;margin:0 0 22px}h2{font-size:24px;margin-top:50px;padding-top:16px;border-top:1px solid var(--line);line-height:1.5}h3{font-size:20px}
p,li{max-width:85ch}li+li{margin-top:9px}blockquote{margin:24px 0;padding:6px 24px;border-left:3px solid var(--accent);background:#f0f4ed;color:#315b4f}
table{width:100%;border-collapse:collapse;margin:24px 0;font-size:14px;line-height:1.75}th{text-align:left;background:#edf1e9}th,td{padding:14px;border:1px solid var(--line);vertical-align:top}
.diagram{overflow:auto;margin:28px 0;border:1px solid var(--line);border-radius:10px;background:#fff;padding:16px}.diagram svg{display:block;max-width:100%;height:auto;margin:auto}
pre{overflow:auto;padding:12px;background:#eff0e9;border-radius:6px;white-space:pre-wrap;overflow-wrap:anywhere}code{font-size:.92em;background:#eff0e9;padding:2px 5px;border-radius:4px}footer{font-size:13px;color:var(--muted);text-align:center}
@media(max-width:700px){body{font-size:16px}header{padding:40px 22px 20px}main{padding:22px 12px}article{padding:24px 20px}h2{font-size:21px}nav{gap:16px;padding:10px;font-size:13px}table{display:block;overflow:auto}th,td{min-width:125px}.diagram svg{min-width:450px}.note{padding:16px}}
@media print{nav{display:none}body{background:white;font-size:11pt}header{padding:10px}header h1{font-size:30pt}main{padding:0}article{border:0;padding:0}h2{break-after:avoid}table,.diagram{break-inside:avoid}}
"""
explanation = render("draft.md")
rules = render("SKILL.md")
prompts = render("prompts.md")
# 两个来源中可能出现相同标题；分别加前缀，保证页面锚点唯一。
explanation = re.sub(r'(<h[1-6] )id="([^"]+)"', r'\1id="ex-\2"', explanation)
rules = re.sub(r'(<h[1-6] )id="([^"]+)"', r'\1id="rule-\2"', rules)
prompts = re.sub(r'(<h[1-6] )id="([^"]+)"', r'\1id="prompt-\2"', prompts)
explanation = re.sub(r'<h2 id="ex-04[^"]*"', '<h2 id="handoff"', explanation)
explanation = re.sub(r'<h2 id="ex-08[^"]*"', '<h2 id="decisions"', explanation)
page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>无知审判 · 使用说明 v1.0</title><style>{style}</style></head>
<body><header><div class="eyebrow">IGNORANCE TRIAL / 1.0</div>
<h1>无知审判</h1><p>在投入具体工作之前，找出最可能让下一步走错方向的未知，并决定怎样处理。</p>
<span class="pill">已落实 · 自动启动先确认</span></header>
<nav aria-label="页面导航"><a href="#prompts">调用提示词</a><a href="#explanation">使用说明</a><a href="#handoff">gstack 归属</a><a href="#decisions">已落实选择</a><a href="#rules">规则全文</a></nav>
<main><div class="note"><strong>前置澄清后移交。</strong><br>进入 gstack 后由它衔接适用阶段；出现当前阶段难以处理的实质性整体歧义时，再经确认有限澄清。</div>
<article id="prompts">{prompts}</article><article id="explanation">{explanation}</article><article id="rules">{rules}</article>
<footer>生成自 draft.md、SKILL.md、prompts.md 与同名 Mermaid 图。阅读页是派生副本。<br>2026-10-03 · 本页可离线阅读与打印</footer></main></body></html>"""
(base / "index.html").write_text(page)
print(base / "index.html")
