"""
游戏常量定义
"""

# 游戏窗口设置
SCREEN_WIDTH = 600      # 窗口宽度（像素）
SCREEN_HEIGHT = 600     # 窗口高度（像素）
SCREEN_TITLE = "贪吃蛇游戏 - Snake Game"

# 游戏网格设置
GRID_SIZE = 20          # 每个网格的大小（像素）
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE    # 网格列数
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE  # 网格行数

# 游戏速度设置
INITIAL_SPEED = 0.1     # 初始速度（秒/帧）
SPEED_INCREMENT = 0.002 # 每次吃食物速度增加量

# 颜色定义
COLOR_BACKGROUND = "black"   # 背景图缺失时的纯色 fallback
COLOR_SNAKE_HEAD = "green"   # 蛇头：深绿背景上的小光点
COLOR_SNAKE_BODY = "cyan"    # 蛇身：与背景同色系但更亮，确保可辨识
COLOR_FOOD = "red"            # 食物：红色高对比，醒目
COLOR_TEXT = "white"          # 分数文字：白色保证可读
COLOR_GAME_OVER = "red"      # Game Over 文字：红色警示

# 资源文件
BACKGROUND_IMAGE = "assets/snake_bg.jpg"  # 背景图相对路径（相对项目根目录）

# 游戏规则
INITIAL_SNAKE_LENGTH = 3           # 初始蛇长度
FOOD_SCORE = 10                    # 每个食物得分
HIGH_SCORE_FILE = "high_score.txt" # 最高分存储文件

# 方向定义
DIRECTIONS = {
    "up": (0, 1),
    "down": (0, -1),
    "left": (-1, 0),
    "right": (1, 0)
}

OPPOSITE_DIRECTIONS = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left"
}