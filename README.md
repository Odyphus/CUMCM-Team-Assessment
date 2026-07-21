# CUMCM-Team-Assessment

[![快捷下载 CUMCM-Team-Assessment.html](https://img.shields.io/badge/快捷下载-CUMCM--Team--Assessment.html-4338ca?style=for-the-badge&logo=html5&logoColor=white)](https://github.com/Odyphus/CUMCM-Team-Assessment/releases/latest/download/CUMCM-Team-Assessment.html)

点击上方快捷下载按钮，然后在浏览器中打开 `CUMCM-Team-Assessment.html` 文件即可使用。

[![License: MIT](https://img.shields.io/badge/license-MIT-4338ca.svg)](LICENSE)
![Runtime: HTML CSS JavaScript](https://img.shields.io/badge/runtime-HTML%20%2F%20CSS%20%2F%20JavaScript-047857.svg)

CUMCM-Team-Assessment 是一个面向数学建模竞赛团队的能力梳理工具。它把能力描述拆成 42 个可观察项目，队员分别填写后，可以在同一浏览器里比较训练画像、角色意愿和能力缺口。

项目只有一个 `CUMCM-Team-Assessment.html`，没有构建步骤，也不需要服务器。

![CUMCM-Team-Assessment 首页](docs/screenshot.png)

## 功能

- A、B、C 三类训练画像和通用能力，共 42 项；
- 每项有独立的 0—5 级行为标准，并记录成果证据等级；
- 9 项实战校准，用来补充纯自评；
- 生成个人报告、训练建议和角色讨论建议；
- 导入 2—3 份个人 JSON，比较题型适配、分工和能力短板；
- 自动保存在当前浏览器，可导出 JSON、Markdown，也可打印为 PDF；
- 支持深浅色、键盘操作、移动端和减少动态效果偏好。

## 界面

| 能力评分 | 个人报告 |
|---|---|
| ![能力评分](docs/assessment-preview.png) | ![个人报告](docs/report-preview.png) |

移动端：

<img src="docs/screenshot-mobile.png" alt="移动端首页" width="320">

## 开始使用

### 本地打开

1. 点击 README 顶部的快捷下载按钮，或下载、克隆整个仓库；
2. 在浏览器中打开 `CUMCM-Team-Assessment.html`；
3. 直接填写。进度会保存在当前浏览器的 `localStorage` 中。

页面不需要安装依赖。若浏览器限制 `file://` 页面的本地存储，可以改用任意静态文件服务器，或发布到 GitHub Pages。

### GitHub Pages

在仓库中打开 **Settings → Pages**，选择 **Deploy from a branch**，再选择 `main` 和 `/ (root)`。由于项目入口使用自定义文件名，发布后请使用包含完整文件名的地址：

~~~text
https://<用户名>.github.io/<仓库名>/CUMCM-Team-Assessment.html
~~~

## 建议用法

1. 2—3 名队员独立填写，不互相对答案；
2. 按自己能否完成具体任务评分，不按“听说过”或“感觉会”评分；
3. 为已评分项目选择证据等级；
4. 每人导出一份 JSON，在“团队汇总”中导入；
5. 把结果当成讨论清单，再用 6 小时小模拟或完整限时赛复核。

导出的 JSON 含个人资料、评分和角色意愿。不要把真实队员数据提交到公开仓库、Issue 或 Pull Request。

## 计算方式

设项目评分为 `s_i`，范围 0—5；项目权重为 `w_i`，每章合计 100；证据系数为 `c_i`。

~~~text
章节自评分   = Σ(s_i / 5 × w_i)
证据校准分   = Σ(s_i / 5 × w_i × c_i)
~~~

证据系数如下：

| 证据等级 | 系数 | 含义 |
|---|---:|---|
| 暂无实证 | 0.80 | 主要凭印象判断 |
| 跟随复现 | 0.88 | 完成过教程、课堂作业或提示较多的复现 |
| 独立作品 | 0.95 | 有可运行代码、报告、论文片段或独立复现 |
| 限时 / 竞赛 | 1.00 | 在限时模拟、竞赛或科研项目中完成并可复核 |

未填写实战校准时，综合准备指数为：

~~~text
0.62 × max(A, B, C) + 0.38 × 通用能力
~~~

填写后，公式改为：

~~~text
0.52 × max(A, B, C) + 0.28 × 通用能力 + 0.20 × 实战校准
~~~

团队题型适配使用最强成员、第二覆盖成员、团队均值和通用能力：

~~~text
0.50 × Top1 + 0.28 × Top2 + 0.12 × 团队均值 + 0.10 × 通用能力
~~~

题型意愿会再乘以 0.96、1.00 或 1.03。角色匹配由相关能力与角色意愿加权；标记为“不考虑”的角色不会进入分工候选。单人数据不生成团队结论，第四名不同成员的导入会被拒绝。

## 方法边界

这些分数是项目维护者设计的启发式指标，没有经过心理测量、预测效度或获奖结果验证。A、B、C 是本项目为了训练讨论整理的画像，不代表竞赛官方固定题型分类。

按《全国大学生数学建模竞赛章程》，每队最多 3 名学生。赛事安排和当年要求请以[竞赛官网](https://www.mcm.edu.cn/)及[当年通知](https://www.mcm.edu.cn/html_cn/node/9d8e511fe7a1447b35f53a82c908e2e0.html)为准；项目本身与竞赛组委会没有隶属或背书关系。[竞赛章程](https://www.mcm.edu.cn/html_cn/block/44e92058f537729c6b6a62a3662ee417.html)

未评分项目按 0 计入章节总分，因此未完成的报告通常偏低。阈值和建议适合找讨论点，不适合给队员贴标签。

## 数据与隐私

应用运行时没有统计脚本、第三方 SDK 或主动上传请求。以下数据会留在当前浏览器，直到点击“清空”或清除站点数据：

- 个人资料、评分和证据；
- 角色意愿；
- 已导入的队员数据。

JSON 文件由使用者自行保管。公共设备上建议使用昵称，并在离开前清空数据。

README 顶部的下载与状态徽章由 shields.io 提供，浏览仓库页面时会请求该服务；这与 `CUMCM-Team-Assessment.html` 的运行无关。部署到 GitHub Pages 后，托管平台仍可能记录常规访问日志。

## 浏览器与验证

本次发布使用 Microsoft Edge 完成自动回归，覆盖：

- 1440 px 桌面与 390 px 移动视口；
- 深浅色、视图切换、键盘标签页、批量证据对话框；
- 本地保存、个人报告、打印样式；
- JSON 结构和范围校验、恶意 HTML 载荷、重复成员与三人上限；
- 控制台错误和外部网络请求。

当前版本在回归中没有控制台错误、移动端横向溢出或外部运行请求。Chrome、Firefox 和 Safari 建议使用当前稳定版本；欢迎提交兼容性反馈。

## 项目结构

~~~text
CUMCM-Team-Assessment/
├── .gitignore
├── .nojekyll
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── CUMCM-Team-Assessment.html
└── docs/
    ├── assessment-preview.png
    ├── report-preview.png
    ├── screenshot-mobile.png
    └── screenshot.png
~~~

## 调整能力项

打开 `CUMCM-Team-Assessment.html`，搜索 `const APP_DATA =`。每个项目包含 `id`、`title`、`weight`、`tags`、`summary` 和 6 条 `levels`。

修改时请检查：

- 项目 ID 不重复；
- 每章权重合计 100；
- 评分档位完整覆盖 0—5；
- 角色公式引用的项目仍然存在。

涉及权重、阈值或公式的修改，请在 Pull Request 中写清依据与影响。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

安全问题请按 [SECURITY.md](SECURITY.md) 报告，不要在公开 Issue 中附带可执行载荷或真实个人数据。

## 许可证

项目使用 [MIT License](LICENSE)。版权所有者：Odyphus。
