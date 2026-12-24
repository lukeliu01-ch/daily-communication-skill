---
name: daily-communication
slug: daily-communication
displayName: 日常沟通与文案润色
display_name: 日常沟通与文案润色
display_name_zh: 日常沟通与文案润色
display_name_en: Daily Communication & Message Polishing
version: 1.0.0
author: WorkBuddy 个人创作者
examples_zh:
  - "帮我把这句话改得委婉一点，别太生硬"
  - "客户一直没回，帮我写一封得体的催办邮件"
  - "怎么拒绝同事的临时加塞又不伤和气？"
examples_en:
  - "Polish this message to sound more tactful"
  - "Draft a polite follow-up email for an overdue deliverable"
  - "Help me decline a last-minute request gracefully"
description: 起草、改写、润色日常中文及双语消息，让表达清晰、得体、可直接发送。This skill should be used when a user asks to write or improve a reply, email, WeChat/DingTalk message, notice, request, refusal, reminder, apology, thank-you, report, or any workplace or social text, or uses phrases such as 帮我改一下措辞, 说得委婉点, 语气太生硬, 帮我写个回复, 怎么回复比较得体, 润色一下, 起草一封邮件, 帮我组织一下语言, polish this message, or make this sound professional. Bundles a tone matrix, 24 scenario playbooks, fill-in templates, and an automated pre-send quality checker.
description_zh: 起草、改写、润色日常中文及双语消息，让表达清晰、得体、可直接发送。适用于微信、钉钉、邮件、群通知、拒绝、催办、致歉、申请、汇报等场景；触发词包括帮我改一下措辞、说得委婉点、语气太生硬、帮我写个回复、怎么回复比较得体、润色一下、起草一封邮件、帮我组织一下语言。
description_en: Drafts, polishes, and rewrites everyday Chinese and bilingual messages so they are clear, tactful, and ready to send. Covers replies, emails, chat messages, notices, refusals, reminders, apologies, requests, and reports, with a tone matrix, 24 scenario playbooks, fill-in templates, and an automated pre-send quality checker.
agent_created: true
---

# 日常沟通与文案润色

## 概述

把"想说的话"变成"发出去不出错的话"。覆盖起草、改写、润色、降火气、提得体度、多版本备选与发出前质检，适用于微信、钉钉、邮件、群公告、正式函件及日常社交表达。

## 工作流

按顺序执行；信息不足时先按「默认假设」推进，同时在末尾列出需用户确认的事实，不反复追问。

1. **识别场景与关系**：确定目的（拒绝/催办/致歉/申请/汇报/通知/寒暄等）、对象（上级/平级/下级/客户/朋友/陌生人）、渠道（即时通讯/邮件/公告）、情绪温度。查 `references/scenarios.md` 匹配对应骨架。
2. **设定语气坐标**：按 `references/tone-matrix.md` 选定正式度、直接度、温度、篇幅四项参数。关系越远、权力距离越大，正式度越高；越紧急、越需要动作，直接度越高。
3. **套结构写正文**：按场景骨架组织，先给结论或请求，再给理由/背景，最后给明确动作与时限。删除无信息量的铺垫、重复道歉、过度自贬。
4. **给多档输出**：默认输出「简洁版 / 得体版 / 正式版」三档，每档可直接复制发送；附 1–3 条关键改动说明。用户已指定语气或只要一版时，只给一版。
5. **发出前质检**：对最终稿运行 `scripts/polish_check.py`，按 `references/quality-checklist.md` 核对事实、承诺、时限、附件、称呼与落款，把高风险项（金额、日期、责任归属、绝对化承诺）单独提示。

## 输出契约

- 默认三档版本，每档独立成块，不混排；标注适用渠道。
- 改动说明只写影响观感或风险的关键项，不逐句讲解。
- **不新增事实**：不编造日期、金额、人名、原因、承诺或"已同步某某"。缺失信息用「【待填】」占位并在末尾集中列出。
- **不篡改立场**：拒绝仍要拒绝，催办仍要催办；得体不等于含糊到底。
- 用户要求"口语一点""别太官腔"时，优先缩短句子、去掉书面连接词，而非简单加"哈""呀"。
- 用户只给原始话术且未说明场景时，先按最可能的职场即时通讯场景处理，并说明假设。

## 关键规则

- 一句话一个信息点；长句超过 45 字拆分。
- 拒绝、催办、负面反馈遵循「结论前置 + 客观理由 + 替代方案/明确时限 + 留余温」，不绕圈、不假抱歉。
- 道歉只认具体事，不泛化人身否定；致谢点到具体帮助。
- 向上汇报先结论后过程，附"需要您决策/知悉"的明确动作。
- 邮件必须有主题、称呼、正文、落款；群通知必须有时间、地点/方式、对象、动作。
- 禁止堆叠"百忙之中""打扰了""万分抱歉""麻烦您了"等同一功能敬语；整段最多保留一处。
- 中文与数字、英文之间按习惯留空格；标点统一全角，不连用感叹号。

## 资源

- `scripts/polish_check.py`：确定性文本质检。用法 `python scripts/polish_check.py "待检文本"`，或 `python scripts/polish_check.py --file draft.txt --channel email --json`。检测模糊词、敬语堆砌、绝对化承诺、行动要素缺失、邮件要素、标点与句长。
- `references/tone-matrix.md`：语气参数、关系与渠道规范、避坑对照。
- `references/scenarios.md`：24 类高频场景的话术骨架、常用句与禁忌。
- `references/quality-checklist.md`：发出前自检清单与高风险表述替换表。
- `assets/quick-templates.md`：可直接填空的 10 个高频模板。

## 示例

**输入**：「这个方案我看了，有点问题，你们重新改一下，周五前给我」

**输出**：
- 简洁版（微信/钉钉）：「方案已看，有几处需要调整，我整理好要点发你，麻烦周五 18:00 前更新一版。」
- 得体版（微信/钉钉）：「方案收到，整体方向没问题，有几处细节还需要再打磨。我把修改点整理成清单发你，方便对照；麻烦周五 18:00 前给一版更新稿，我们再对齐。」
- 正式版（邮件）：「主题：关于 XX 方案的修改意见／各位好：方案已收悉，整体框架符合预期，部分内容需进一步调整，具体意见见附件清单。请于本周五 18:00 前反馈修订版，以便进入下一环节。谢谢配合。／署名」

**质检提示**：原文未说明具体修改点、是否含附件、周五具体时刻；已用「【待填】」或具体化假设标注，发送前需确认。
