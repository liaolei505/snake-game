# 贪吃蛇游戏 (Snake Game)

这是一个按照软件工程标准流程开发的贪吃蛇游戏，包含完整的开发文档和模块化代码。

## 项目结构

```
snake_game_project/
├── main.py              # 程序入口
├── config/              # 配置模块
│   └── constants.py     # 游戏常量定义
├── game/               # 游戏核心模块
│   ├── __init__.py
│   ├── engine.py       # 游戏引擎
│   ├── state.py        # 游戏状态管理
│   ├── snake.py        # 蛇控制
│   ├── food.py         # 食物管理
│   ├── collision.py    # 碰撞检测
│   ├── score.py        # 分数管理
│   └── ui.py           # 用户界面
├── utils/              # 工具模块（预留）
├── tests/              # 测试代码（预留）
└── docs/               # 文档目录
```

## 开发文档

模块化设计，各职责独立成文件，模块设计见 `game/` 下各文件 docstring。

> 注：`docs/` 目录为预留，暂无独立设计文档。

## 运行要求

- Python 3.6+
- turtle图形库（Python标准库）
- tkinter（Python标准库，turtle的底层依赖）
- **Pillow ≥ 10.0**（用于加载背景图；缺失时自动降级为纯色背景，不影响游戏）

## 安装依赖

```bash
pip install -r requirements.txt
```

## 如何运行

### 方法1：直接运行
```bash
cd snake_game_project
python main.py
```

### 方法2：添加执行权限后运行
```bash
cd snake_game_project
chmod +x main.py
./main.py
```

## 游戏控制

- **方向键**：控制蛇的移动方向（上、下、左、右）
- **R 键**：游戏结束后重新开始
- **Q 键**：退出游戏

## 游戏特性

### 核心功能
- 完整的MVC架构设计
- 模块化代码，易于维护和扩展
- 实时分数显示和最高分记录
- 碰撞检测（墙壁、自身、食物）
- 游戏速度随分数增加而提高
- **AI 生成背景图**（暗绿渐变），缺失 Pillow/图片时自动降级为纯色背景

### 技术特性
- 面向对象设计
- 异常处理机制
- 配置文件管理
- 最高分持久化存储

## 设计模式

本项目采用以下设计模式：

1. **MVC模式**：分离模型、视图、控制器
2. **单例模式**：游戏状态管理
3. **工厂模式**：游戏对象创建
4. **观察者模式**：事件处理

## 扩展性

游戏设计具有良好的扩展性，可以轻松添加：

1. **新游戏模式**：限时模式、无尽模式
2. **新游戏元素**：障碍物、特殊食物
3. **视觉效果**：动画、特效
4. **音效系统**：背景音乐、音效
5. **网络功能**：多人对战、排行榜

## 测试

运行单元测试（19 项，覆盖 snake/food/collision/score）：
```bash
cd snake_game_project
python -m pytest tests/ -v          # 需安装 pytest
# 或用标准库（无需额外依赖）：
python -m unittest discover -s tests -v
```

## 故障排除

### 常见问题

1. **游戏窗口没有打开**
   - 确保系统支持图形界面
   - 检查DISPLAY环境变量（Linux/macOS）

2. **键盘控制无效**
   - 点击游戏窗口使其获得焦点
   - 检查键盘映射

3. **游戏运行太慢/太快**
   - 修改`config/constants.py`中的`INITIAL_SPEED`参数

### 错误处理
游戏包含错误处理与降级机制：
- 背景图加载失败（缺 Pillow / 文件丢失 / 格式错）→ 降级为纯色背景，不阻断游戏
- 游戏循环异常 → 打印错误并安全退出
- 死亡时终端打印死因（`[死亡] 撞墙/自碰撞: ...`），便于排查"为何突然 game over"

## 贡献指南

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交 Issue
- 发送邮件

---

## 版本记录

### v1.0.0（2026-06-29）— 首个可玩发布版

集成 AI 背景图并修复 4 个阻断性 bug，首次实跑可玩：

| # | 修复 | 文件 |
|---|------|------|
| 1 | **一启动就 Game Over**：蛇默认方向 right，旧初始化把蛇头放在最左端，第一帧 move 时新蛇头压在原第二段身体上 → 自碰撞。改为蛇头放在移动方向前方端，身体向后排列 | `game/snake.py` |
| 2 | **背景图只占右下角**：`create_image` 用了 `anchor="nw"`，但 turtle canvas 坐标 (0,0) 在窗口中心而非左上角，图片整体偏到右下。改 `anchor="center"` 铺满全屏 | `game/ui.py` |
| 3 | **帧率减半 + 键盘卡顿**：`ontimer` 与 `time.sleep` 双重计时，且 sleep 阻塞 mainloop。删除 sleep，节拍纯由 `ontimer` 控制 | `game/engine.py` |
| 4 | **Game Over 文字第二次起错位重叠**：`goto(0,-50)` 后不复位。`draw_game_over` 开头 `goto(0,0)` 复位 | `game/ui.py` |

另：食物生成范围从 `±(GRID//2-1)` 收为 `±(GRID//2-2)`，避免食物落在 ±280 撞墙线导致蛇去吃时先撞墙。

**验证**：19 项单元测试全过；WSL 无 display 环境用 mock 渲染层 + 手动驱动逻辑的方式验证了修复（自碰撞 bug 即靠此定位）。

---
**版本**: v1.0.0  
**最后更新**: 2026-06-29