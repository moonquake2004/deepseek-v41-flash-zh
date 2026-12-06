# -*- coding: utf-8 -*-
"""Build English, Chinese, and Bilingual HTML editions for DeepSeek Elastic Compute (DSec)."""
import html
import json
import os
import sys

sys.path.insert(0, "/tmp/dsec_work")
from dsec_zh_part1 import ZH_PART1
from dsec_zh_part2 import ZH_PART2, FIG_CAPS_ZH, TAB_CAPS_ZH

REPO_DIR = "/Users/waterfly/gemini工作区/deepseek-v41-flash-zh"
EN_DATA = json.load(open("/tmp/dsec_work/dsec_en.json", encoding="utf-8"))
ZH_DATA = {**ZH_PART1, **ZH_PART2}

esc = lambda s: html.escape(str(s), quote=False)

AFTER_FIGS = {
    "3.1. Overview": [1],
    "4.1. Lifecycle and Bursty Demand": [2, 3],
    "4.2. Environment Diversity and Setup Pressure": [4],
    "4.3. Sparse Utilization and High-Density Execution": [5, 6, 7],
    "4.4. Large Image Working Sets and Low Fanout": [8],
    "5. Core System Mechanisms": [9],
    "8.2. On-Demand Image Loading": [10],
    "8.3. Composable Image Layers: EROFS vs. Tar": [11],
    "8.4. Memory under Overcommit": [12],
    "8.5. CPU QoS under Overcommit": [13],
}

AFTER_TABLES = {
    "2.2. Sandbox Backends": [1],
    "4.2. Environment Diversity and Setup Pressure": [2],
    "4.4. Large Image Working Sets and Low Fanout": [3],
}


def render_table_html(num, lang="en"):
    cap_en = EN_DATA["tabcaps"][str(num)]
    cap_en_body = cap_en.split("| ", 1)[1] if "| " in cap_en else cap_en
    cap_zh_body = TAB_CAPS_ZH[num]
    if lang == "en":
        cap = f"<b>Table {num} |</b> {esc(cap_en_body)}"
    elif lang == "zh":
        cap = f"<b>表 {num} |</b> {esc(cap_zh_body)}"
    else:
        cap = f"<b>Table {num} / 表 {num} |</b> {esc(cap_en_body)}<br><span style='color:#4b5563'>{esc(cap_zh_body)}</span>"

    if num == 1:
        if lang == "zh":
            rows = """
            <thead><tr><th class="l">特性指标</th><th>FnCall</th><th>容器 (Container)</th><th>MicroVM</th><th>Full VM</th></tr></thead>
            <tbody>
              <tr><td class="l">运行时性能</td><td>●●●</td><td>●●○</td><td>●◐○</td><td>●○○</td></tr>
              <tr><td class="l">依赖体积开销</td><td>○○○</td><td>●●●</td><td>●●●</td><td>●●○</td></tr>
              <tr><td class="l">隔离强度</td><td>○○○</td><td>●●○</td><td>●●●</td><td>●●●</td></tr>
              <tr><td class="l">完整 OS 功能</td><td>○○○</td><td>●○○</td><td>●●○</td><td>●●●</td></tr>
              <tr><td class="l">资源开销</td><td>○○○</td><td>●○○</td><td>●●○</td><td>●●●</td></tr>
              <tr><td class="l">典型场景</td><td>类 OJ 任务<br>GPU 算子执行</td><td>软件工程 (SWE)<br>工具使用</td><td>安全攻防<br>Computer-use</td><td>商用桌面 OS<br>图形渲染</td></tr>
            </tbody>"""
        else:
            rows = """
            <thead><tr><th class="l">Characteristic</th><th>FnCall</th><th>Container</th><th>MicroVM</th><th>Full VM</th></tr></thead>
            <tbody>
              <tr><td class="l">Runtime Performance</td><td>●●●</td><td>●●○</td><td>●◐○</td><td>●○○</td></tr>
              <tr><td class="l">Dependency footprint</td><td>○○○</td><td>●●●</td><td>●●●</td><td>●●○</td></tr>
              <tr><td class="l">Isolation level</td><td>○○○</td><td>●●○</td><td>●●●</td><td>●●●</td></tr>
              <tr><td class="l">Full OS functionality</td><td>○○○</td><td>●○○</td><td>●●○</td><td>●●●</td></tr>
              <tr><td class="l">Resource overhead</td><td>○○○</td><td>●○○</td><td>●●○</td><td>●●●</td></tr>
              <tr><td class="l">Scenarios</td><td>OJ-like tasks<br>GPU kernel exec</td><td>SWE<br>Tool use</td><td>Security<br>Computer use</td><td>COTS OS<br>Graphics</td></tr>
            </tbody>"""
    elif num == 2:
        if lang == "zh":
            rows = """
            <thead><tr><th class="l">后端 (Backend)</th><th>基础镜像数</th><th>工作区数</th><th>快照数</th><th>总存储大小</th></tr></thead>
            <tbody>
              <tr><td class="l">Container</td><td>11,266</td><td>102,171</td><td>–</td><td>82.8 TB</td></tr>
              <tr><td class="l">MicroVM</td><td>2</td><td>53,590</td><td>4,889</td><td>50.9 TB</td></tr>
            </tbody>"""
        else:
            rows = """
            <thead><tr><th class="l">Backend</th><th>Base images</th><th>Workspaces</th><th>Snapshots</th><th>Aggregate size</th></tr></thead>
            <tbody>
              <tr><td class="l">Container</td><td>11,266</td><td>102,171</td><td>–</td><td>82.8 TB</td></tr>
              <tr><td class="l">MicroVM</td><td>2</td><td>53,590</td><td>4,889</td><td>50.9 TB</td></tr>
            </tbody>"""
    else:
        if lang == "zh":
            rows = """
            <thead><tr><th class="l">镜像类型</th><th>C++</th><th>Go</th><th>Java</th><th>JavaScript</th><th>Python</th></tr></thead>
            <tbody>
              <tr><td class="l">实际访问数据占比</td><td>8.7%</td><td>13.3%</td><td>9.2%</td><td>4.2%</td><td>6.0%</td></tr>
              <tr><td class="l">镜像总大小</td><td>4.9 GB</td><td>4.1 GB</td><td>12.1 GB</td><td>9.6 GB</td><td>6.0 GB</td></tr>
            </tbody>"""
        else:
            rows = """
            <thead><tr><th class="l">Image type</th><th>C++</th><th>Go</th><th>Java</th><th>JavaScript</th><th>Python</th></tr></thead>
            <tbody>
              <tr><td class="l">Accessed data</td><td>8.7%</td><td>13.3%</td><td>9.2%</td><td>4.2%</td><td>6.0%</td></tr>
              <tr><td class="l">Image size</td><td>4.9 GB</td><td>4.1 GB</td><td>12.1 GB</td><td>9.6 GB</td><td>6.0 GB</td></tr>
            </tbody>"""
    return f'<div class="tblwrap"><table class="tbl"><caption>{cap}</caption>{rows}</table></div>'


def render_figure_html(num, lang="en"):
    cap_en = EN_DATA["figcaps"][str(num)]
    cap_en_body = cap_en.split("| ", 1)[1] if "| " in cap_en else cap_en
    cap_zh_body = FIG_CAPS_ZH[num]
    if lang == "en":
        cap = f"<b>Figure {num} |</b> {esc(cap_en_body)}"
    elif lang == "zh":
        cap = f"<b>图 {num} |</b> {esc(cap_zh_body)}"
    else:
        cap = f"<b>Figure {num} / 图 {num} |</b> {esc(cap_en_body)}<br><span style='color:#4b5563'>{esc(cap_zh_body)}</span>"
    return f'<figure><img src="figs/dsec/fig-{num:02d}.png" alt="Figure {num}"><figcaption>{cap}</figcaption></figure>'


BASE_CSS = """
  @page { size: A4; margin: 16mm 15mm; }
  * { box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    font-size: 10.2pt; line-height: 1.72; color: #1a1a1a; margin: 0; background: #fff;
  }
  .wrap { max-width: 900px; margin: 0 auto; padding: 28px 24px 60px; }
  .cover { text-align: center; padding: 36px 16px 32px; border-bottom: 2px solid #e5e7eb; margin-bottom: 26px; }
  .badge { display: inline-block; background: #2563eb; color: #fff; border-radius: 4px; padding: 2px 10px; font-size: 9.5pt; margin-bottom: 12px; }
  h1.doc-title { font-size: 21pt; font-weight: 800; line-height: 1.3; margin: 6px 0; color: #111; }
  .title-sub { font-size: 13.5pt; color: #4b5563; margin: 6px 0; }
  .meta { color: #6b7280; font-size: 9.5pt; margin-top: 14px; line-height: 1.75; }
  .toc { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 14px 18px; margin-bottom: 26px; columns: 2; column-gap: 24px; font-size: 9.5pt; }
  .toc a { color: #1e3a8a; text-decoration: none; }
  .toc a:hover { text-decoration: underline; }
  .toc .l1 { font-weight: 700; margin: 4px 0 2px; break-inside: avoid; }
  .toc .l2 { padding-left: 1.2em; color: #475569; margin: 2px 0; break-inside: avoid; }
  h2 { font-size: 14.5pt; margin: 1.5em 0 0.55em; border-bottom: 2px solid #2563eb; padding-bottom: 4px; color: #111; page-break-after: avoid; }
  h3 { font-size: 12pt; margin: 1.2em 0 0.4em; color: #1e3a8a; page-break-after: avoid; }
  p { margin: 0.55em 0; text-align: justify; }
  .bi-pair { margin: 0.8em 0; padding: 10px 14px; background: #fafbfc; border-left: 3px solid #cbd5e1; border-radius: 0 6px 6px 0; page-break-inside: avoid; }
  .bi-en { color: #1f2937; margin-bottom: 6px; font-size: 9.8pt; }
  .bi-zh { color: #111827; font-size: 10.2pt; }
  figure { margin: 16px 0; text-align: center; page-break-inside: avoid; }
  figure img { max-width: 100%; border: 1px solid #e5e7eb; border-radius: 4px; }
  figcaption { font-size: 9pt; color: #4b5563; margin-top: 6px; text-align: left; line-height: 1.55; }
  figcaption b { color: #111; }
  .tblwrap { margin: 14px 0; overflow-x: auto; page-break-inside: avoid; }
  table.tbl { border-collapse: collapse; width: 100%; font-size: 9pt; }
  table.tbl caption { text-align: left; font-size: 9.2pt; color: #374151; margin-bottom: 6px; line-height: 1.5; }
  table.tbl th, table.tbl td { border: 1px solid #d1d5db; padding: 6px 8px; text-align: center; }
  table.tbl th { background: #eff6ff; font-weight: 700; color: #1e3a8a; }
  table.tbl td.l, table.tbl th.l { text-align: left; }
  table.tbl tr:nth-child(even) td { background: #f9fafb; }
  ol.refs { font-size: 8.5pt; line-height: 1.55; color: #374151; padding-left: 1.8em; }
  ol.refs li { margin: 4px 0; }
"""


def sec_level(title):
    if title == "Abstract":
        return 2
    prefix = title.split(" ", 1)[0].rstrip(".")
    return 3 if "." in prefix else 2


def build_html(mode):
    # mode: "en", "zh", "bi"
    titles = {
        "en": "DeepSeek Elastic Compute (DSec) Technical Report (English)",
        "zh": "DeepSeek Elastic Compute (DSec) 技术报告（中文译本）",
        "bi": "DeepSeek Elastic Compute (DSec) 技术报告（中英对照）",
    }
    badges = {
        "en": "English Re-typeset · 英文重排版",
        "zh": "中文全译本 · Chinese Translation",
        "bi": "中英对照版 · Bilingual Edition",
    }

    toc_items = []
    body_parts = []
    for idx, sec in enumerate(EN_DATA["sections"]):
        en_t = sec["title"]
        zh_t, zh_paras = ZH_DATA[en_t]
        en_paras = sec["paras"]
        assert len(en_paras) == len(zh_paras), f"Mismatch in {en_t}: {len(en_paras)} vs {len(zh_paras)}"

        lvl = sec_level(en_t)
        aid = f"sec-{idx}"
        if mode == "en":
            h_txt = en_t
        elif mode == "zh":
            h_txt = zh_t
        else:
            h_txt = f"{en_t} / {zh_t}"

        toc_cls = "l1" if lvl == 2 else "l2"
        toc_items.append(f'<div class="{toc_cls}"><a href="#{aid}">{esc(h_txt)}</a></div>')
        body_parts.append(f'<h{lvl} id="{aid}">{esc(h_txt)}</h{lvl}>')

        for ep, zp in zip(en_paras, zh_paras):
            if mode == "en":
                body_parts.append(f"<p>{esc(ep)}</p>")
            elif mode == "zh":
                body_parts.append(f"<p>{esc(zp)}</p>")
            else:
                body_parts.append(
                    f'<div class="bi-pair"><div class="bi-en">{esc(ep)}</div>'
                    f'<div class="bi-zh">{esc(zp)}</div></div>'
                )

        for tnum in AFTER_TABLES.get(en_t, []):
            body_parts.append(render_table_html(tnum, mode))
        for fnum in AFTER_FIGS.get(en_t, []):
            body_parts.append(render_figure_html(fnum, mode))

    # References
    ref_title = "References" if mode == "en" else ("参考文献" if mode == "zh" else "References / 参考文献")
    toc_items.append(f'<div class="l1"><a href="#refs">{esc(ref_title)}</a></div>')
    body_parts.append(f'<h2 id="refs">{esc(ref_title)}</h2>')
    body_parts.append('<ol class="refs">' + "".join(f"<li>{esc(r)}</li>" for r in EN_DATA["refs"]) + "</ol>")

    doc = f"""<!DOCTYPE html>
<html lang="{"en" if mode == "en" else "zh-CN"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titles[mode])}</title>
<style>{BASE_CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="cover">
    <div class="badge">{badges[mode]}</div>
    <h1 class="doc-title">DeepSeek Elastic Compute (DSec): A Sandbox Infrastructure for Effective Agentic Training at Scale</h1>
    <div class="title-sub">{"大规模智能体训练的弹性沙箱基础设施" if mode != "en" else "Technical Report (arXiv:2609.22978)"}</div>
    <div class="meta">
      Author / 作者：DeepSeek-AI &amp; Tsinghua University（research@deepseek.com）<br>
      Source / 原文：arXiv:2609.22978v1 [cs.DC] · 2026-09-19 · 31 Pages<br>
      {"非官方译本与重排版仅供学习交流，技术细节请以官方英文原版 PDF 为准。" if mode != "en" else "Re-typeset from the official arXiv PDF for web and print reading."}
    </div>
  </div>
  <div class="toc">
    {"".join(toc_items)}
  </div>
  {"".join(body_parts)}
</div>
</body>
</html>"""
    return doc


OUT_FILES = {
    "en": os.path.join(REPO_DIR, "DeepSeek-Elastic-Compute-Technical-Report-English.html"),
    "zh": os.path.join(REPO_DIR, "DeepSeek-Elastic-Compute-技术报告-中文译本.html"),
    "bi": os.path.join(REPO_DIR, "DeepSeek-Elastic-Compute-技术报告-中英对照.html"),
}

for m, path in OUT_FILES.items():
    content = build_html(m)
    open(path, "w", encoding="utf-8").write(content)
    print(f"Wrote {os.path.basename(path)} ({len(content):,} bytes)")
