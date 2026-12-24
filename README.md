# daily-communication

WorkBuddy Skill：把「想说的话」变成「发出去不出错的话」。起草、改写、润色日常中文及双语消息，默认输出**简洁版 / 得体版 / 正式版**三档可直接发送的文本，并附关键改动说明与发出前质检。

覆盖微信、钉钉、邮件、群公告、正式函件等渠道，以及拒绝、催办、致歉、申请、汇报、通知、客户跟进等高频场景。

## 特性

- 5 步工作流：定场景关系 → 定语气坐标 → 套结构骨架 → 多档输出 → 发出前质检
- 语气四维坐标（正式度 / 直接度 / 温度 / 篇幅）+ 关系距离 + 渠道规范
- 24 类高频场景话术骨架、常用句与禁忌
- 10 个可直接填空的模板 + 9 项发出前自检清单
- 不编造事实与承诺、不篡改立场、不堆砌敬语
- 零依赖 Python 质检脚本，检测模糊词、敬语堆砌、绝对化承诺、行动/邮件/通知要素与标点句长

## 安装到 WorkBuddy

1. 点击 **Code → Download ZIP** 下载本仓库，解压得到 `daily-communication/` 文件夹。
2. 将该文件夹复制到：
   - Windows：`C:\Users\<用户名>\.workbuddy\skills\`
   - macOS / Linux：`~/.workbuddy/skills/`
3. 重启或刷新 WorkBuddy，直接说：**「帮我把这句话改得委婉点」** 或 **「帮我写一封得体的催办邮件」** 即可触发。

也可把本仓库 URL 发给 WorkBuddy，让其代为安装。

## 命令行独立质检

仅依赖 Python 3（无第三方库）：

```bash
python daily-communication/scripts/polish_check.py "这个方案尽快给我"
```

从文件读取并指定渠道、输出 JSON：

```bash
python daily-communication/scripts/polish_check.py --file draft.txt --channel email --json
```

`--channel` 可选 `auto`（默认自动识别）、`chat`、`email`、`notice`。

质检输出示例：

```text
质检结论：建议调整
渠道：chat | 字数：8 | 句数：1 | 平均句长：8.0 | 最长句：8
[建议] 模糊表达：模糊表述会让对方无法判断截止时间或标准，建议换成具体日期/数值/口径｜命中：尽快
[建议] 行动要素：识别到请求/待办但缺明确截止时间，建议补具体日期与时刻
注：脚本仅做模式匹配，不能替代事实与责任归属核对。
```

## 目录结构

```
daily-communication/
├── SKILL.md                            # WorkBuddy 技能定义（含上架 frontmatter）
├── scripts/
│   └── polish_check.py                 # 发出前文本质检 CLI
├── references/
│   ├── tone-matrix.md                  # 语气参数、关系与渠道规范、措辞替换表
│   ├── scenarios.md                    # 24 类高频场景骨架
│   └── quality-checklist.md            # 9 项自检与高风险表述替换
└── assets/
    └── quick-templates.md              # 10 个填空模板
```

## License

MIT — 见 [LICENSE](LICENSE)。
