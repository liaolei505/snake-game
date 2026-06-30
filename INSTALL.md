# 贪吃蛇游戏 v1.0.0 — 离线安装手册

本包为**完全离线安装版**：无需联网即可在 Windows 上安装运行。
内含项目源码、离线依赖 wheel、本手册、以及 Windows 端生成单 exe 的打包脚本。

---

## 一、包内容

```
snake_game_v1.0.0_offline/
├── INSTALL.md              ← 本手册
├── build_exe.bat           ← Windows 端 PyInstaller 打包脚本（可选，生成单 exe）
├── snake.spec              ← PyInstaller 配置（build_exe.bat 调用）
├── snake_game_project/     ← 游戏源码（主程序）
│   ├── main.py             ← 程序入口
│   ├── game/  config/  assets/  tests/
│   └── requirements.txt
└── wheels/                 ← 离线依赖（Pillow，无需联网）
    ├── pillow-12.2.0-cp312-cp312-win_amd64.whl   ← Python 3.12 用
    └── pillow-12.2.0-cp314-cp314-win_amd64.whl   ← Python 3.14 用
```

---

## 二、运行要求

| 组件 | 要求 | 说明 |
|------|------|------|
| 操作系统 | Windows 10/11 | 64 位 |
| Python | 3.12 或 3.14（64 位） | 本包 wheel 只含这两个版本 |
| tkinter | 随 Python 自带 | 用 python.org 官方安装包即含，见下方"常见问题 Q1" |
| Pillow | 12.2.0 | 已含在 `wheels/`，离线安装，见第三节 |

> **Python 版本说明**：本包的 Pillow wheel 仅为 cp312 / cp314 预编译。
> 若你的 Python 是 3.10/3.11/3.13 等，wheel 无法安装，请改装对应版本的 Python，
> 或在联网机器上 `pip download` 对应 wheel 后放入 `wheels/`。

---

## 三、离线安装步骤（Python wheel 方式）

### 第 1 步：解压
将整个 `snake_game_v1.0.0_offline` 文件夹解压到任意位置，例如 `D:\snake_game_v1.0.0_offline`。

### 第 2 步：确认 Python 版本
打开 cmd（按 `Win+R` 输入 `cmd`），执行：
```cmd
python --version
```
应显示 `Python 3.12.x` 或 `Python 3.14.x`。

> 若显示 3.13 或其他版本，而你本机也有 3.12/3.14，可用完整路径调用，例如：
> `"C:\Users\<你>\AppData\Local\Programs\Python\Python312\python.exe" --version`

### 第 3 步：离线安装 Pillow 依赖
在 cmd 中 `cd` 到本包目录，执行离线安装（`--no-index` 表示不联网，`--find-links` 指向本地 wheel）：
```cmd
cd /d D:\snake_game_v1.0.0_offline
python -m pip install --no-index --find-links wheels\ Pillow
```
看到 `Successfully installed Pillow-12.2.0` 即成功。pip 会自动从 `wheels/` 选取匹配你 Python 版本的 wheel。

> 若报错 `ERROR: Could not find a version`，说明你的 Python 版本不在 3.12/3.14，
> 见第二节"Python 版本说明"。

### 第 4 步：运行游戏
```cmd
cd snake_game_project
python main.py
```
游戏窗口弹出，蛇在暗绿渐变背景上，按方向键控制。

---

## 四、游戏操作

| 按键 | 功能 |
|------|------|
| ↑ ↓ ← → | 控制蛇移动方向 |
| R | 游戏结束后重新开始 |
| Q | 退出游戏 |

**重要**：游戏窗口弹出后，**先用鼠标点一下窗口**让它获得键盘焦点，方向键才会生效。

死亡时，运行游戏的 cmd 窗口会打印死因（`[死亡] 撞墙/自碰撞: ...`），便于排查。

---

## 五、生成单 exe（可选，零配置运行）

如果想要一个**双击即跑、无需安装 Python** 的单文件程序，可用包内的 `build_exe.bat`
在 Windows 上打包（需联网安装 PyInstaller 一次）。

### 前提
- 已装 Python 3.12 或 3.14（含 tkinter）
- 已按第三节装好 Pillow（exe 打包需要 Pillow 已安装）

### 步骤
1. 在 cmd 中 `cd` 到本包目录：
   ```cmd
   cd /d D:\snake_game_v1.0.0_offline
   ```
2. 联网安装 PyInstaller（仅此一次需联网）：
   ```cmd
   python -m pip install pyinstaller
   ```
3. 运行打包脚本：
   ```cmd
   build_exe.bat
   ```
4. 打包完成后，在**离线包根目录**的 `dist\` 下生成 `snake_game.exe`（约 30MB）。
   把这个 exe 单独拷到任何 Windows 机器，**双击即可运行，无需安装 Python 或任何依赖**。

> exe 内已打包 Python 解释器 + tkinter + Pillow + 源码 + 背景图，完全自包含。

---

## 六、常见问题

### Q1：运行报 `ModuleNotFoundError: No module named 'tkinter'`
说明你的 Python 安装包**不含 tcl/tk**（常见于某些精简版或 Linux）。
解决：到 [python.org](https://www.python.org/downloads/) 下载**官方 64 位安装包**重新安装，
安装时勾选 "tcl/tk and IDLE"（默认勾选）。Windows 官方包自带 tkinter，无需额外操作。

### Q2：运行报 `ModuleNotFoundError: No module named 'PIL'`
Pillow 未安装。回到第三节第 3 步执行离线安装。

### Q3：背景图没显示，变成纯黑背景
若 cmd 有提示 `[UI] 未安装 Pillow` 或 `[UI] 背景图未找到`，按提示排查：
- Pillow 未装 → 见 Q2
- `assets/snake_bg.jpg` 缺失 → 确认解压完整，该文件应在 `snake_game_project/assets/` 下

游戏设计了降级机制：背景图加载失败时自动用纯黑背景，**不影响游戏运行**。

### Q4：游戏窗口一闪就关 / 立即 Game Over
v1.0.0 已修复"一启动就 Game Over"的初始化 bug。若仍出现，确认运行的是本包源码（非旧版本）。
若 cmd 一闪而过看不到错误，改为在 cmd 里用 `python main.py` 运行（而非双击），错误信息会留在窗口。

### Q5：方向键没反应
游戏窗口需要键盘焦点。**用鼠标点一下游戏窗口**再按方向键。详见第四节。

### Q6：游戏太快/太慢
修改 `snake_game_project/config/constants.py` 中的 `INITIAL_SPEED`（默认 0.1 秒/帧），
调大变慢（如 0.15），调小变快。改后重新 `python main.py`。

### Q7：离线机器没有 Python，又无法联网装 PyInstaller
单 exe 方案需要**打包机**联网装一次 PyInstaller。建议：在能联网的机器上按第五节生成 exe，
再把 exe 拷到离线机器运行（exe 自包含，离线机器无需 Python）。

---

## 七、验证清单

安装后逐项确认：
- [ ] `python --version` 显示 3.12 或 3.14
- [ ] `python -m pip install --no-index --find-links wheels\ Pillow` 成功
- [ ] `python main.py` 弹出游戏窗口，背景图铺满全屏
- [ ] 点击窗口后方向键能控制蛇
- [ ] 吃红色食物蛇变长、分数增加
- [ ] 撞墙/撞自己 Game Over，按 R 可重开

---

**版本**: v1.0.0  
**打包日期**: 2026-06-30  
**作者**: Claude Code + Obsidian 工作流
