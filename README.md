# CUMCM-Team-Assessment · 数学建模组队测评

**三个人都会写代码，谁愿意主笔？提交前两小时，谁能接手复核？**

先各自做一份测评，再把 2–3 份结果放在一起。你能看到谁想负责哪一块、哪些能力全队都得练、哪些工作还缺替补。固定一位主责，就能试试换一种分工会怎样。

[![下载单文件 HTML](https://img.shields.io/badge/下载单文件_HTML-打开即用-4338ca?style=for-the-badge&logo=html5&logoColor=white)](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/latest/download/CUMCM-Team-Assessment.html)
[![MIT License](https://img.shields.io/badge/license-MIT-047857?style=for-the-badge)](LICENSE)

[完整 ZIP](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/latest/download/CUMCM-Team-Assessment.zip) · [版本记录](https://github.com/Odyphus/CUMCM-Team-Assessment/releases) · [分数怎么算](#分数怎么算) · [数据与隐私](#数据与隐私) · [English](#english)

下载后用浏览器打开 `CUMCM-Team-Assessment.html`。不用注册或安装，断网也能用。想先看效果，点 **团队汇总 → 用示例队伍体验**，虚构队员不会写进你的名单。

## 36 秒看三个人怎么分工

https://github.com/user-attachments/assets/0ab2268f-fac3-435a-a64d-55d09b8f8059

[下载横版 MP4](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/download/v2.1.0/CUMCM-Team-Assessment-Film.mp4) · [下载竖版 MP4](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/download/v2.1.0/CUMCM-Team-Assessment-Vertical.mp4) · [查看示例队伍全图](docs/team-preview.png)

## 先看一次试排

示例里，林溪适合建模，方远擅长编程，夏禾愿意主笔。三个人中只有夏禾愿意主笔且有相应得分。假如方远这次想练建模，固定他来做建模统筹，林溪就会接手程序。再看看哪些工作只能由一个人完成，挑一项做交叉训练。

![固定方远为建模统筹后的另一种分工](docs/assignment-preview.png)

**分工会尊重本人意愿。** 选“不考虑”就不会被安排这项工作。“可辅助”只进入帮手名单。没有人愿意主责时，页面会留下“待协商”，并说明原因。

## 用自己的数据组队

1. **各自独立填写。** 42 项能力分为机理与仿真、测量与辨识、数据与预测、通用与团队。任选一章开始，按能独立完成的任务选 0–5 分，再选一项成果证据。0 分代表未接触，留空代表还没评。
2. **用实战校准。** 9 个情境和角色意愿可以选填。想参加分工试排，记得表明自己对建模、编程、写作的意愿。个人报告会列出相对强项、待练项目和四周计划。
3. **合并测评。** 每位队员在个人报告里导出个人 JSON。负责汇总的人在“团队汇总”里加入自己的测评，再选择或拖入队友的文件。也可以直接导入 2–3 份 JSON。
4. **试排并复核。** 试着固定一位主责。满意后导出团队 Markdown，或点“打印 / PDF”留一份记录。固定人选只在当前页面生效，离开前记得导出。
5. **做一次 6 小时模拟。** 先用 45 分钟定问题和基线，接着跑通代码、写一页结果、换人复现。最后一小时复核薄弱环节，再凭成果更新评分。

| 按自己的实际水平打分 | 看自评和证据校准后的差异 |
|---|---|
| ![能力评分](docs/assessment-preview.png) | ![深色模式的个人报告](docs/report-preview.png) |

<details>
<summary>查看测评首页和手机界面</summary>

![个人测评首页](docs/screenshot.png)

<img src="docs/screenshot-mobile.png" alt="手机上选择实际水平与成果证据" width="320">

</details>

## 已经填过旧版？

在旧版先导出个人 JSON，再用新版 **备份与恢复 → 恢复个人 JSON**。支持本项目 2.0.0 及 2.1.0 的个人文件。恢复前会要求确认，只替换你的个人进度，保留当前队员名单。

- “只看未完成”会把缺评分或缺证据的能力项留下。找不到某项时，可以按编号、关键词或评分依据搜索。
- 团队里的“我”是一份单独的测评副本。修改个人评分后点“更新我的测评”。同一成员交来新文件时可以确认更新，原样重复导入不会新增一人。
- 每份文件上限 1 MiB。一次选中的文件只要有一份损坏、重复或会让队伍超过三人，就保留原名单。文件中的报告分数会根据作答重新计算。

## 分数怎么算

单项自评等级为 `s`，权重为 `w`，证据系数为 `c`。每章的权重合计 100。

~~~text
章节自评分 = Σ(s / 5 × w)
章节校准分 = Σ(s / 5 × w × c)
~~~

| 成果证据 | 系数 | 例子 |
|---|---:|---|
| 暂无实证 | 0.80 | 目前主要凭印象 |
| 跟随复现 | 0.88 | 跟着教程或在提示下跑通过 |
| 独立作品 | 0.95 | 有独立完成的代码、报告或论文片段 |
| 限时 / 竞赛 | 1.00 | 在限时模拟、竞赛或科研项目中完成，可复核 |

没选证据时暂用 0.80。未评分项对当前总分贡献为 0，但不列为已知短板。分项全部留空时显示“—”。题型范围的两端对应未评分项全部取 0 和全部取满分，范围重叠时可能得不出明确建议。

<details>
<summary>查看综合准备指数、选题与分工方法</summary>

A、B、C 和通用能力使用各章校准分。实战校准只对已选情境取平均，再折算为百分制。只要选择了一项，就会使用第二个公式。

~~~text
未填实战 = 0.62 × max(A, B, C) + 0.38 × 通用能力
已填实战 = 0.52 × max(A, B, C) + 0.28 × 通用能力 + 0.20 × 实战校准
~~~

每类题的团队得分先考虑最强成员、第二名和全队平均水平，再乘团队意愿系数。

~~~text
团队题型基础分 = 0.50 × 第一名 + 0.28 × 第二名 + 0.12 × 全队该类题均分 + 0.10 × 全队通用能力均分
~~~

- 个人题型意愿系数依次为 0.94、1.00、1.03。团队取意愿等级的平均值，四舍五入后对应 0.96、1.00、1.03，最高可以得到 103 分。
- 角色按相应能力和意愿加权，最高 105 分。主责人选需要选择“愿承担”或“希望主责”，且匹配分四舍五入后至少为 1 分。没有表态的人要先问意愿。
- 两人每人最多兼任两项，三人每人最多一项。先尽量填满三项主责，再让更多队员参与，最后比较整数匹配总分。分数相同的排法可以一起讨论。
- 单项校准分达到 60 记作能接手。区分共同待练、只有一人能接手、至少两人能接手和待补评分。已有两个人达标的项目，即便第三人没评，也能确认有替补。

</details>

这些分数用于训练讨论，没有经过获奖预测或心理测量验证。A、B、C 是本项目的训练分类。参赛要求请查阅[竞赛官网](https://www.mcm.edu.cn/)和[竞赛章程](https://www.mcm.edu.cn/html_cn/block/44e92058f537729c6b6a62a3662ee417.html)。本项目由个人维护，与竞赛组委会无隶属关系。

## 数据与隐私

应用没有外部运行依赖、统计脚本或主动上传请求。允许本地存储时，浏览器会保存个人资料、作答、队员名单和主题。换文件位置、浏览器或设备可能读不到原进度。请定期导出个人 JSON 和团队报告。

- 个人 JSON 含你的资料和作答，不包含其他队员。团队报告含队员姓名和分工。可以使用昵称，分享前先检查内容。
- 在另一标签页修改了存档时，旧页面会暂停保存。先导出需要的进度，再刷新。损坏的本机存档可在“备份与恢复”里导出原文。
- 公共设备用完后请清空数据，并自行保管下载文件。不要将真实测评提交到公开仓库或 Issue。
- 以上说明针对本地 HTML。浏览 GitHub 首页会加载 shields.io 徽章。自行部署为静态网站时，托管平台可能记录访问日志。

## English

A single-file, offline assessment for two or three mathematical modeling teammates. Rate 42 skills against evidence, compare preferences, try different allocations and export a practice plan. The interface is in Simplified Chinese. [Download the HTML file](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/latest/download/CUMCM-Team-Assessment.html), open it in a browser and select **团队汇总 → 用示例队伍体验** for a fictional team.

## 开发与验证

直接编辑 `CUMCM-Team-Assessment.html` 即可，无需构建。题库在 `const APP_DATA =`，修改评分规则时请说明依据和影响。贡献流程和自动测试见 [CONTRIBUTING.md](CONTRIBUTING.md)，报告安全问题请看 [SECURITY.md](SECURITY.md)。

2.1.0 在 Windows 上用 Edge、Chrome 的隔离浏览器环境进行了离线检查，覆盖 320–1440 px 视口、深浅色、键盘、存档、导入导出与打印。手机尺寸使用浏览器模拟。截图中的队员和分数均为虚构示例。

[MIT License](LICENSE) © Odyphus
