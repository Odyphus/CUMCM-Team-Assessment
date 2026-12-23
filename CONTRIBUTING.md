# 参与贡献

CUMCM-Team-Assessment 是单文件项目。大多数修改只涉及 `CUMCM-Team-Assessment.html` 或文档，不需要安装依赖。

## 提交 Issue 前

- 先搜索是否已有同类问题；
- 写明浏览器、系统、复现步骤和预期结果；
- 可以附脱敏截图，不要上传真实队员的 JSON；
- 安全漏洞不要公开披露，按 [SECURITY.md](SECURITY.md) 处理。

权重、阈值或能力描述属于方法变更。请说明实际训练或历年题依据，以及它会怎样影响其他项目。

## 本地检查

修改后直接打开 `CUMCM-Team-Assessment.html`，至少检查：

1. 桌面和 390 px 左右的移动视口；
2. 浅色、深色、键盘焦点和四个主标签页；
3. 填写、清空字段、刷新后的本地保存结果；
4. 个人报告、Markdown / JSON 导出和打印；
5. JSON 正常往返、恶意内容、越界值和损坏文件；
6. 2—3 人团队、重复导入、第四名拒绝和“不考虑”角色；
7. 控制台没有新增错误，页面运行时没有意外网络请求。

如果调整 `APP_DATA`，还要确认总项目数、ID 唯一性、每章权重和 0—5 级描述。

### 自动回归

使用者只需打开 HTML。下面的 Python 与 Playwright 只用于开发测试。可在独立的 Python 3.10+ 环境运行。

~~~sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest discover -s tests -v
~~~

已经安装 Edge 或 Chrome 时，可以跳过下载 Chromium，在运行测试前设置环境变量 `TEAM_BROWSER` 为 `msedge` 或 `chrome`。例如在 PowerShell 使用 `$env:TEAM_BROWSER="msedge"`。设置 `TEAM_HTML` 为解压后 HTML 的路径，可以对实际下载包执行同一组检查。

测试从文件入口打开应用，每个用例使用独立的离线环境和虚构数据。检查旧版 JSON 往返、清空后刷新、跨标签页冲突、损坏存档的保留、未评项与零分、分工意愿、固定人选、导出的数字与屏幕显示。移动视口和打印样式检查之外，还需实际导出 PDF，检查分页、文字和图表。

## Pull Request

一个 Pull Request 只处理一个主题。说明中写清：

- 改了什么，为什么改；
- 如何验证；
- 是否影响评分、导出格式或隐私边界；
- UI 变化前后的截图。

请保持项目无需构建、单文件可运行。不要为了单次修改引入框架或运行时依赖。

