"""
游戏状态管理模块
"""
import time
from config import constants


class GameState:
    """
    游戏状态管理器
    管理游戏的运行状态、分数、速度等信息
    """

    def __init__(self):
        # 游戏运行状态
        self.is_running = False    # 游戏是否正在运行
        self.is_paused = False     # 游戏是否暂停
        self.is_game_over = False  # 游戏是否结束

        # 游戏参数
        self.speed = constants.INITIAL_SPEED  # 当前游戏速度
        self.score = 0                        # 当前分数
        self.high_score = 0                   # 历史最高分
        self.food_eaten = 0                   # 吃到的食物数量

        # 游戏统计
        self.start_time = None     # 游戏开始时间
        self.play_time = 0         # 游戏进行时间（秒）

    def start(self):
        """开始游戏"""
        if not self.is_running:
            self.is_running = True
            self.is_game_over = False
            self.is_paused = False
            self.start_time = time.time()
            self.score = 0
            self.food_eaten = 0
            self.speed = constants.INITIAL_SPEED

    def pause(self):
        """暂停游戏"""
        if self.is_running and not self.is_game_over:
            self.is_paused = True

    def resume(self):
        """恢复游戏"""
        if self.is_running and self.is_paused:
            self.is_paused = False

    def game_over(self):
        """游戏结束"""
        self.is_running = False
        self.is_game_over = True
        self.update_play_time()

    def restart(self):
        """重新开始游戏"""
        self.start()

    def update_play_time(self):
        """更新游戏时间"""
        if self.start_time:
            self.play_time = time.time() - self.start_time

    def increase_score(self, points=constants.FOOD_SCORE):
        """增加分数"""
        self.score += points
        self.food_eaten += 1

        # 每吃5个食物，速度增加一次
        if self.food_eaten % 5 == 0:
            self.speed = max(0.05, self.speed - constants.SPEED_INCREMENT)

    def update_high_score(self):
        """更新最高分"""
        if self.score > self.high_score:
            self.high_score = self.score
            return True
        return False