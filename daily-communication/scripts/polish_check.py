#!/usr/bin/env python3
"""发出前文本质检：模糊表达、敬语堆砌、绝对化承诺、行动要素与渠道要素。

用法：
  python polish_check.py "待检文本"
  python polish_check.py --file draft.txt --channel email
  python polish_check.py --file draft.txt --json
  echo "待检文本" | python polish_check.py -
"""

import argparse
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VAGUE = [
    "尽快", "稍后", "回头", "这两天", "过几天", "有空", "差不多", "大概",
    "应该吧", "适当", "尽量", " sooner or later", "asap", "soon",
]
OVER_POLITE = [
    "百忙之中", "打扰了", "不好意思", "麻烦您", "万分抱歉", "实在抱歉",
    "请多多包涵", "劳烦", "感谢您的耐心", "辛苦您了",
]
ABSOLUTE = [
    "我保证", "绝对没问题", "肯定不会", "一定会", "全责", "全部由我负责",
    "已经和领导说好", "包在我身上", "绝对", "永远", "完全没问题",
]
EMOTIONAL = [
    "！！！", "!!", "？？", "怎么还没", "你总是", "你从来", "明显是你们",
    "受不了", "随便", "都行", "反正",
]
REQUEST_MARKERS = ["麻烦", "请", "需要", "申请", "安排", "确认", "提交", "反馈", "发我", "给我", "提供", "回复", "改一下"]
TIME_PATTERN = re.compile(
    r"(\d{1,2}\s*[:：]\s*\d{2}|\d{1,2}\s*月\s*\d{1,2}\s*[日号]|"
    r"\d{4}[-/]\d{1,2}[-/]\d{1,2}|周[一二三四五六日天]|"
    r"今天|明天|后天|本周|下周|月底|周[一二三四五六日天]前|"
    r"\d+\s*(天|小时|个工作日|周))"
)
ACTOR_PATTERN = re.compile(r"(我|您|你|麻烦|负责|@|各位|谁)")
EMAIL_SUBJECT = re.compile(r"(主题|Subject)\s*[:：]", re.I)
EMAIL_SALUTATION = re.compile(r"(您好|你好|各位好|大家好|老师|总|您好：)")
EMAIL_SIGNATURE = re.compile(r"(署名|此致|敬礼|顺祝|谢谢|感谢|部门|联系方式)")
NOTICE_PLACE = re.compile(r"(地点|位置|会议室|方式|线上|线下|链接|地址)")


def find_hits(text, terms):
    low = text.lower()
    return sorted({t.strip() for t in terms if t.strip() and t.strip().lower() in low})


def split_sentences(text):
    parts = re.split(r"[。！？!?；;\n]+", text)
    return [p.strip() for p in parts if p.strip()]


def detect_channel(text, explicit):
    if explicit and explicit != "auto":
        return explicit
    if EMAIL_SUBJECT.search(text) or ("您好" in text and re.search(r"\n\s*\S{1,20}\s*$", text)):
        return "email"
    if re.search(r"(通知|公告)\s*[:：]?", text) and ("时间" in text or "地点" in text):
        return "notice"
    return "chat"


def analyze(text, channel="auto"):
    channel = detect_channel(text, channel)
    clean = re.sub(r"\s+", "", text)
    sentences = split_sentences(text)
    lengths = [len(re.sub(r"\s+", "", s)) for s in sentences]
    issues = []

    def add(level, category, message, evidence=None):
        issues.append({"level": level, "category": category, "message": message, "evidence": evidence or []})

    vague = find_hits(text, VAGUE)
    if vague:
        add("warn", "模糊表达", "模糊表述会让对方无法判断截止时间或标准，建议换成具体日期/数值/口径", vague)

    polite = find_hits(text, OVER_POLITE)
    if len(polite) >= 3:
        add("warn", "敬语堆砌", "同类客套出现 3 处以上，建议减到 1 处并直接进正题", polite)

    absolute = find_hits(text, ABSOLUTE)
    if absolute:
        add("high", "绝对化承诺", "涉及可控范围外的保证，建议改为附条件表述并明确前提", absolute)

    emotional = find_hits(text, EMOTIONAL)
    if emotional:
        add("warn", "情绪/对抗风险", "可能被读作施压或情绪化表达，建议改为客观事实 + 具体诉求", emotional)

    need_time = any(m in text for m in REQUEST_MARKERS)
    has_time = bool(TIME_PATTERN.search(text))
    if need_time and not has_time:
        add("warn", "行动要素", "识别到请求/待办但缺明确截止时间，建议补具体日期与时刻")

    if need_time and not ACTOR_PATTERN.search(text):
        add("warn", "行动要素", "未指明责任人或对接人，建议明确由谁执行、向谁反馈")

    if channel == "email":
        missing = []
        if not EMAIL_SUBJECT.search(text):
            missing.append("主题")
        if not EMAIL_SALUTATION.search(text):
            missing.append("称呼")
        if not EMAIL_SIGNATURE.search(text):
            missing.append("落款/致谢")
        if missing:
            add("warn", "邮件要素", "邮件缺少：" + "、".join(missing))

    if channel == "notice":
        missing = []
        if not TIME_PATTERN.search(text):
            missing.append("时间")
        if not NOTICE_PLACE.search(text):
            missing.append("地点/方式")
        if not re.search(r"(对象|人员|各位|全体|参加|参与)", text):
            missing.append("对象")
        if not re.search(r"(请|需|完成|提交|参加|到场|回复)", text):
            missing.append("动作要求")
        if missing:
            add("warn", "通知要素", "通知缺少：" + "、".join(missing))

    long_sents = [s for s in sentences if len(re.sub(r"\s+", "", s)) > 45]
    if long_sents:
        add("info", "可读性", "存在超过 45 字的长句，建议拆分（一句一个信息点）", [s[:60] + "…" for s in long_sents[:3]])

    long_paras = [p.strip() for p in re.split(r"\n\s*\n", text) if len(re.sub(r"\s+", "", p)) > 180]
    if long_paras:
        add("info", "排版", "存在超过 180 字的段落，建议分段或改为编号列表")

    if "！！" in text or "!!" in text or "？？" in text:
        add("warn", "标点", "连续感叹号/问号易显得情绪化，建议改为陈述句")
    if re.search(r"[，。；：][a-zA-Z0-9]", text) or re.search(r"[a-zA-Z0-9][,;:]", text):
        add("info", "标点", "中英文标点混用，建议统一为全角中文标点")

    stats = {
        "chars": len(clean),
        "sentences": len(sentences),
        "avg_sentence_chars": round(sum(lengths) / len(lengths), 1) if lengths else 0,
        "max_sentence_chars": max(lengths) if lengths else 0,
        "channel": channel,
    }
    verdict = "需复核" if any(i["level"] == "high" for i in issues) else (
        "建议调整" if issues else "可发送"
    )
    return {"verdict": verdict, "stats": stats, "issues": issues}


def format_report(result):
    s = result["stats"]
    lines = [
        f"质检结论：{result['verdict']}",
        f"渠道：{s['channel']} | 字数：{s['chars']} | 句数：{s['sentences']} | 平均句长：{s['avg_sentence_chars']} | 最长句：{s['max_sentence_chars']}",
    ]
    if not result["issues"]:
        lines.append("未发现明显表达风险；仍需人工核对事实、日期、金额与承诺。")
    else:
        label = {"high": "高危", "warn": "建议", "info": "提示"}
        for i in result["issues"]:
            ev = ("｜命中：" + "、".join(i["evidence"])) if i["evidence"] else ""
            lines.append(f"[{label[i['level']]}] {i['category']}：{i['message']}{ev}")
    lines.append("注：脚本仅做模式匹配，不能替代事实与责任归属核对。")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="日常沟通文案发出前质检")
    parser.add_argument("text", nargs="?", default=None, help="待检文本，传 - 表示从标准输入读取")
    parser.add_argument("--file", help="从 UTF-8 文本文件读取")
    parser.add_argument("--channel", choices=["auto", "chat", "email", "notice"], default="auto")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    elif args.text == "-":
        text = sys.stdin.read()
    elif args.text:
        text = args.text
    else:
        parser.error("请提供文本、--file 或通过标准输入传入")

    if not text.strip():
        parser.error("待检文本为空")

    result = analyze(text, args.channel)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else format_report(result))


if __name__ == "__main__":
    main()
