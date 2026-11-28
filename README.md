# 期末倒计时 · 每日计划本

> 一个用 Python + tkinter 写的小桌面工具：打开就知道离期末考试还有几天，顺手把今天要做的事记下来。

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![tkinter](https://img.shields.io/badge/GUI-tkinter-informational) ![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

<p align="center">
  <img src="docs/screenshot.png" alt="界面截图" width="430">
</p>

## 功能

- **考试倒计时**：居中显示「距离 X 年 X 月 X 日 期末考试还有 N 天」，最后 7 天自动变红
- **改考试日期**：输入框填 `2027-01-10` 这种格式，点「保存日期」即写入 `config.json`，下次打开仍是新日期
- **每日计划本**：输入一条计划 → 「添加计划」入列表并落盘；选中一条 → 「删除选中」；内容存在 `plans.json`
- **数据本地化**：`config.json` / `plans.json` 就在程序旁边，打包成 exe 后也一样（会跟着 exe 走，而不是临时解压目录）
- **单文件 exe**：PyInstaller 打包，双击即用，不需要装 Python

## 下载

不想装 Python：直接到 [Releases](https://github.com/uhura666/exam-countdown/releases/latest) 下 `ExamCountdown-v1.0.0.exe`，解压即用。

## 运行

```bash
python main.py
```

只依赖标准库，无需 `pip install`。

## 打包成 exe

```bash
pip install -r requirements.txt
pyinstaller "期末倒计时.spec"
```

产物在 `dist/期末倒计时.exe`，可连同 `config.json`、`plans.json` 一起拷走。

> `.spec` 里已经配好 `console=False`（不弹黑框）、`icon=['app.ico']`（自定义图标）和 `upx=True`（体积压缩）。

## 配置文件

首次运行若没有配置，默认考试日期为 `2027-01-10`；点「保存日期」后会生成：

```json
{
  "exam_date": "2027-01-10"
}
```

计划数据 `plans.json` 是一个字符串数组：

```json
[
  "复习高数第三章",
  "背 50 个单词"
]
```

两个文件都写进 `.gitignore` 了——个人数据不跟着仓库走。

## 目录结构

```
.
├── main.py             # 全部逻辑：倒计时 + 计划本
├── app.ico             # 窗口 / exe 图标
├── 期末倒计时.spec      # PyInstaller 打包配置
├── requirements.txt    # 打包依赖（运行时零依赖）
├── docs/screenshot.png # README 里的界面截图
└── .gitignore          # 忽略 build/ dist/ 与个人数据
```

## 说明

- 界面字体用「微软雅黑」，Windows 上开箱即用；其他平台需自行改 `font=("微软雅黑", ...)`。
- 日期格式固定为 `YYYY-MM-DD`，填错会弹窗提示而不是崩掉。
- 数据保存在程序所在目录：如果放在 `C:\Program Files` 这类只读位置，写盘会失败，建议放用户目录。
