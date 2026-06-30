"""
用户界面模块
"""
import turtle
from config import constants


class UIManager:
    """
    用户界面管理器
    处理所有UI相关功能：绘制、输入、窗口管理
    """

    def __init__(self):
        self.screen = None
        self.score_display = None
        self.game_over_display = None
        self.snake_graphics = []    # 蛇的图形对象列表
        self.food_graphic = None    # 食物的图形对象
        self._background_photo = None  # 背景图 PhotoImage 引用（防 GC）

    def initialize(self):
        """初始化图形界面"""
        # 创建主窗口
        self.screen = turtle.Screen()
        self.screen.title(constants.SCREEN_TITLE)
        self.screen.bgcolor(constants.COLOR_BACKGROUND)
        self.screen.setup(constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)
        self.screen.tracer(0)  # 关闭自动刷新

        # 加载并绘制背景图（在所有 turtle 对象之前，确保在最底层）
        self._load_background()

        # 创建分数显示
        self.score_display = turtle.Turtle()
        self.score_display.speed(0)
        self.score_display.color(constants.COLOR_TEXT)
        self.score_display.penup()
        self.score_display.hideturtle()
        self.score_display.goto(0, constants.SCREEN_HEIGHT // 2 - 40)

        # 创建游戏结束显示（初始隐藏）
        self.game_over_display = turtle.Turtle()
        self.game_over_display.speed(0)
        self.game_over_display.color(constants.COLOR_GAME_OVER)
        self.game_over_display.penup()
        self.game_over_display.hideturtle()
        self.game_over_display.goto(0, 0)

        # 初始化食物图形
        self.food_graphic = turtle.Turtle()
        self.food_graphic.shape("circle")
        self.food_graphic.color(constants.COLOR_FOOD)
        self.food_graphic.penup()
        self.food_graphic.speed(0)

    def draw_snake(self, snake_positions):
        """
        绘制蛇
        参数：
            snake_positions: 蛇的所有段位置列表
        算法：
        1. 确保有足够数量的图形对象
        2. 更新每个图形对象的位置和颜色
        """
        # 确保有足够数量的图形对象
        while len(self.snake_graphics) < len(snake_positions):
            segment = turtle.Turtle()
            segment.shape("square")
            segment.penup()
            segment.speed(0)
            self.snake_graphics.append(segment)

        # 隐藏多余的图形对象
        for i in range(len(snake_positions), len(self.snake_graphics)):
            self.snake_graphics[i].hideturtle()

        # 更新每个图形对象
        for i, (x, y) in enumerate(snake_positions):
            graphic = self.snake_graphics[i]
            graphic.goto(x, y)

            # 蛇头用不同颜色
            if i == 0:
                graphic.color(constants.COLOR_SNAKE_HEAD)
            else:
                graphic.color(constants.COLOR_SNAKE_BODY)

            graphic.showturtle()

    def draw_food(self, food_position):
        """绘制食物"""
        if food_position:
            self.food_graphic.goto(food_position)
            self.food_graphic.showturtle()

    def draw_score(self, score_text):
        """绘制分数"""
        self.score_display.clear()
        self.score_display.write(score_text, align="center",
                                font=("Arial", 16, "bold"))

    def draw_game_over(self, game_over_text):
        """绘制游戏结束画面"""
        self.game_over_display.clear()
        # 复位到中心：上次 draw_game_over 末尾 goto(0, -50) 会残留，
        # hide_game_over 只 clear 不复位，否则第二次起主文字会错位到 (0, -50)。
        self.game_over_display.goto(0, 0)
        self.game_over_display.write(game_over_text, align="center",
                                    font=("Arial", 24, "bold"))

        # 绘制重新开始提示
        restart_text = "按 R 重新开始，按 Q 退出"
        self.game_over_display.goto(0, -50)
        self.game_over_display.write(restart_text, align="center",
                                    font=("Arial", 16))

    def hide_game_over(self):
        """隐藏游戏结束画面"""
        self.game_over_display.clear()

    def update(self):
        """更新画面"""
        self.screen.update()

    def cleanup(self):
        """清理资源"""
        if self.screen:
            self.screen.bye()

    def _load_background(self):
        """加载并绘制背景图。

        使用 PIL 打开 JPEG → resize 到窗口尺寸 → 转 tkinter PhotoImage →
        绘制到 turtle 底层 Canvas 的最下层。
        任何步骤失败（缺 Pillow、文件丢失、格式错）都降级为纯色背景，
        不影响游戏运行。
        """
        try:
            from PIL import Image, ImageTk  # 仅在需要时导入，缺包不阻断模块 import
        except ImportError:
            print("[UI] 未安装 Pillow, 背景图未加载, 使用纯色背景")
            return

        import os
        # 计算项目根目录（ui.py 位于 game/ 下，上两级是项目根）
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        bg_path = os.path.join(project_root, constants.BACKGROUND_IMAGE)

        if not os.path.exists(bg_path):
            print(f"[UI] 背景图未找到: {bg_path}, 使用纯色背景")
            return

        try:
            img = Image.open(bg_path)
            img = img.resize(
                (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT),
                Image.LANCZOS,
            )
            photo = ImageTk.PhotoImage(img)
            # 必须保存引用，否则会被 Python GC 回收导致图片不显示
            self._background_photo = photo

            # turtle 经 setworldcoordinates 后, canvas 坐标 (0,0) 落在窗口中心
            # (不是左上角!), 故用 anchor="center" 让图片中心对齐窗口中心,
            # 600x600 图片正好铺满 600x600 窗口。
            # 旧实现用 anchor="nw" 把图片左上角对齐窗口中心 → 图片整体偏到右下,
            # 窗口左上空黑、只露出右下角一块 (turtle 官方 bgpic 同样用 center 锚)。
            canvas = self.screen.getcanvas()
            bg_id = canvas.create_image(0, 0, image=photo, anchor="center")
            # 强制把背景图层放到最底
            canvas.tag_lower(bg_id)
        except Exception as e:
            print(f"[UI] 背景图加载失败: {e}, 使用纯色背景")

    def bind_keyboard(self, on_up, on_down, on_left, on_right, on_restart, on_quit):
        """绑定键盘事件"""
        self.screen.listen()
        self.screen.onkeypress(on_up, "Up")
        self.screen.onkeypress(on_down, "Down")
        self.screen.onkeypress(on_left, "Left")
        self.screen.onkeypress(on_right, "Right")
        self.screen.onkeypress(on_restart, "r")
        self.screen.onkeypress(on_quit, "q")