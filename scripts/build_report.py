#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CQI 持续质量改进方案生成器
读入结构化结果 JSON，生成 MD 文档 + 精美网页版 HTML（主色 #C8102E）。

用法：
  python build_report.py --input result.json --md-out plan.md --html-out plan.html
  python build_report.py --input result.json --html-out plan.html        # 仅 HTML
  python build_report.py --demo --md-out plan.md --html-out plan.html    # 用内置小样本跑通

输入 JSON 结构（字段缺失以「待企业补充」占位）：
{
  "project": "降低 XX 焊接不良率",
  "scope": "A 线焊接工位 / 产品族 P1",
  "current": "当前不良率 3.2%，月报废损失约 12 万",
  "target": {"baseline":"3.2%","goal":"≤1.0%","due":"2026-Q3"},
  "root_cause": {"method":"鱼骨图(5M1E)","content":"焊接参数未标准化、焊工技能参差"},
  "actions": [{"what":"建立焊接参数标准卡","who":"工艺-王工","when":"2026-03","where":"A线","why":"参数失控","how":"DOE 验证后固化 SOP"}],
  "verify": "实施 60 天后不良率降至 0.9%，趋势稳定",
  "standardize": "更新 SOP 与 FMEA，纳入日常点检",
  "next": "横展至 B 线，识别新课题",
  "status": "实施中"
}
"""

import argparse
import json
import sys
import html
from datetime import datetime


PRIMARY = "#C8102E"  # 主色


def esc(s):
    return html.escape(str(s), quote=True)


def load_result(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def fmt(v, placeholder="待企业补充"):
    if v is None:
        return placeholder
    if isinstance(v, str) and v.strip() == "":
        return placeholder
    return v


def list_pairs(items, keys):
    out = []
    if not items:
        return ["• " + "（待企业补充）"]
    for it in items:
        if isinstance(it, dict):
            out.append("• " + " ｜ ".join(esc(fmt(it.get(k))) for k in keys))
        else:
            out.append("• " + str(it))
    return out


# ----------------------------- MD -----------------------------
def build_md(r):
    L = []
    L.append(f"# CQI 持续质量改进方案\n")
    L.append(f"> 项目：**{esc(fmt(r.get('project')))}** ｜ 状态：{esc(fmt(r.get('status')))} ｜ 生成：{datetime.now().strftime('%Y-%m-%d %H:%M')}\n")

    L.append("## 一、选题与背景（Plan）\n")
    L.append(f"- 范围：{fmt(r.get('scope'))}")
    L.append("")

    L.append("## 二、现状把握（Plan）\n")
    L.append(fmt(r.get("current")))
    L.append("")

    L.append("## 三、目标设定（Plan）\n")
    t = r.get("target") or {}
    L.append(f"- 基准值：{fmt(t.get('baseline'))}")
    L.append(f"- 目标值：{fmt(t.get('goal'))}")
    L.append(f"- 期限：{fmt(t.get('due'))}")
    L.append("")

    L.append("## 四、根因分析（Plan）\n")
    rc = r.get("root_cause") or {}
    L.append(f"- 方法：{fmt(rc.get('method'))}")
    L.append(f"- 内容：{fmt(rc.get('content'))}")
    L.append("")

    L.append("## 五、对策制定（Do · 5W1H）\n")
    L.extend(list_pairs(r.get("actions"), ["what", "who", "when", "where", "why", "how"]))
    L.append("")

    L.append("## 六、实施与验证（Check）\n")
    L.append(fmt(r.get("verify")))
    L.append("")

    L.append("## 七、标准化（Act）\n")
    L.append(fmt(r.get("standardize")))
    L.append("")

    L.append("## 八、回头与下一步（Act）\n")
    L.append(fmt(r.get("next")))
    L.append("")

    L.append("> 本报告由 CQI持续质量改进技能生成，具体内容以企业实际立项与评审结论为准。")
    return "\n".join(L)


# ----------------------------- HTML -----------------------------
CSS = f"""
:root{{--primary:{PRIMARY};--bg:#f7f8fa;--card:#fff;--ink:#1f2933;--muted:#6b7280;}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.7;padding:32px}}
.wrap{{max-width:1040px;margin:0 auto}}
header{{background:linear-gradient(135deg,var(--primary),#9c0c24);color:#fff;border-radius:16px;
  padding:30px 34px;margin-bottom:28px;box-shadow:0 8px 24px rgba(200,16,46,.25)}}
header h1{{font-size:27px;letter-spacing:1px}}
header .meta{{margin-top:12px;font-size:14px;opacity:.95}}
.badge{{display:inline-block;background:rgba(255,255,255,.2);border-radius:6px;padding:3px 10px;margin-right:8px;font-size:13px}}
.sec{{background:var(--card);border-radius:14px;padding:24px 26px;box-shadow:0 4px 16px rgba(0,0,0,.06);margin-bottom:22px}}
.sec h2{{font-size:20px;margin-bottom:14px;border-left:5px solid var(--primary);padding-left:12px}}
.sec p{{white-space:pre-wrap;margin:0 0 6px}}
ul{{list-style:none;padding-left:0}}
ul li{{padding:7px 0;border-bottom:1px dashed #eee;font-size:15px}}
.goal{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:8px}}
.gcard{{background:#fdeef0;border-radius:10px;padding:14px;border-top:4px solid var(--primary);text-align:center}}
.gcard b{{display:block;color:var(--primary);font-size:22px;margin:4px 0}}
footer{{text-align:center;color:var(--muted);font-size:12px;margin-top:18px}}
@media(max-width:720px){{.goal{{grid-template-columns:1fr}}}}
"""


def build_html(r):
    t = r.get("target") or {}
    rc = r.get("root_cause") or {}

    def items_li(items, keys):
        out = []
        for it in (items or []):
            if isinstance(it, dict):
                out.append("<li>" + " ｜ ".join(esc(fmt(it.get(k))) for k in keys) + "</li>")
            else:
                out.append(f"<li>{esc(it)}</li>")
        if not out:
            out.append('<li style="color:#9ca3af">（待企业补充）</li>')
        return "\n".join(out)

    goal_html = (
        f'<div class="goal">'
        f'<div class="gcard">基准值<b>{esc(fmt(t.get("baseline")))}</b></div>'
        f'<div class="gcard">目标值<b>{esc(fmt(t.get("goal")))}</b></div>'
        f'<div class="gcard">期限<b>{esc(fmt(t.get("due")))}</b></div>'
        f'</div>'
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>CQI 改进方案 · {esc(fmt(r.get('project')))}</title>
<style>{CSS}</style></head>
<body><div class="wrap">
<header>
  <h1>CQI 持续质量改进方案</h1>
  <div class="meta">
    <span class="badge">项目 {esc(fmt(r.get('project')))}</span>
    <span class="badge">状态 {esc(fmt(r.get('status')))}</span>
    <span class="badge">{datetime.now().strftime('%Y-%m-%d %H:%M')}</span>
  </div>
</header>

<section class="sec">
  <h2>一、选题与背景（Plan）</h2>
  <p>范围：{esc(fmt(r.get('scope')))}</p>
</section>

<section class="sec">
  <h2>二、现状把握（Plan）</h2>
  <p>{esc(fmt(r.get('current')))}</p>
</section>

<section class="sec">
  <h2>三、目标设定（Plan）</h2>
  {goal_html}
</section>

<section class="sec">
  <h2>四、根因分析（Plan）</h2>
  <p>方法：{esc(fmt(rc.get('method')))}</p>
  <p>{esc(fmt(rc.get('content')))}</p>
</section>

<section class="sec">
  <h2>五、对策制定（Do · 5W1H）</h2>
  <ul>{items_li(r.get('actions'), ['what','who','when','where','why','how'])}</ul>
</section>

<section class="sec">
  <h2>六、实施与验证（Check）</h2>
  <p>{esc(fmt(r.get('verify')))}</p>
</section>

<section class="sec">
  <h2>七、标准化（Act）</h2>
  <p>{esc(fmt(r.get('standardize')))}</p>
</section>

<section class="sec">
  <h2>八、回头与下一步（Act）</h2>
  <p>{esc(fmt(r.get('next')))}</p>
</section>

<footer>本报告由 CQI持续质量改进技能生成 · 具体内容以企业实际立项与评审结论为准</footer>
</div></body></html>"""


# ----------------------------- demo -----------------------------
def demo_result():
    return {
        "project": "降低 XX 焊接不良率",
        "scope": "A 线焊接工位 / 产品族 P1",
        "current": "当前焊接不良率 3.2%，月报废损失约 12 万元，客诉 2 起/季。",
        "target": {"baseline": "3.2%", "goal": "≤1.0%", "due": "2026-Q3"},
        "root_cause": {
            "method": "鱼骨图(5M1E)",
            "content": "主因：①焊接参数未标准化（机/法）；②焊工技能参差、无上岗认证（人）；③来料间隙超差未被前工序拦截（料）。"
        },
        "actions": [
            {"what": "建立焊接参数标准卡并固化 SOP", "who": "工艺-王工", "when": "2026-03",
             "where": "A 线", "why": "参数失控", "how": "DOE 验证后写入控制计划"},
            {"what": "焊工技能评定与上岗认证", "who": "品质-张工", "when": "2026-04",
             "where": "培训室", "why": "人因波动", "how": "理论+实操考核≥80分"},
            {"what": "前工序增加间隙全检", "who": "生产-李工", "when": "2026-04",
             "where": "冲压后", "why": "来料不良流入", "how": "检具 100% 检测"}
        ],
        "verify": "实施 60 天后不良率降至 0.9%，连续 4 周趋势稳定，客诉归零。",
        "standardize": "更新 SOP、FMEA 与控制计划，焊接参数纳入日常 SPC 点检。",
        "next": "横展至 B 线同类工位，识别新课题（如涂装附着力）回到 Plan。",
        "status": "实施中"
    }


def main():
    ap = argparse.ArgumentParser(description="CQI 改进方案生成器")
    ap.add_argument("--input", help="结构化结果 JSON 路径")
    ap.add_argument("--md-out", help="输出 MD 路径")
    ap.add_argument("--html-out", help="输出 HTML 路径")
    ap.add_argument("--demo", action="store_true", help="用内置小样本生成（便于跑通校验）")
    args = ap.parse_args()

    if args.demo:
        r = demo_result()
    elif args.input:
        try:
            r = load_result(args.input)
        except Exception as e:
            sys.stderr.write(f"读取输入失败：{e}\n")
            sys.exit(1)
    else:
        sys.stderr.write("请提供 --input 或 --demo。\n")
        sys.exit(1)

    if args.md_out:
        with open(args.md_out, "w", encoding="utf-8") as f:
            f.write(build_md(r))
        sys.stderr.write(f"MD 已生成：{args.md_out}\n")
    if args.html_out:
        with open(args.html_out, "w", encoding="utf-8") as f:
            f.write(build_html(r))
        sys.stderr.write(f"HTML 已生成：{args.html_out}\n")
    if not args.md_out and not args.html_out:
        sys.stderr.write("未指定 --md-out / --html-out，无输出。\n")


if __name__ == "__main__":
    main()
