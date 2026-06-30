"""
食物类模块
"""
import random
from config import constants


class Food:
    """
    食物类
    管理食物的生成和位置
    """

    def __init__(self):
        self.position = (0, 0)      # 食物位置 (x, y)
        self.is_active = False      # 食物是否激活

    def generate(self, occupied_positions):
        """
        生成新食物
        参数：
            occupied_positions: 被占用的位置列表（蛇身位置）
        算法：
        1. 生成随机网格坐标
        2. 转换为像素坐标
        3. 检查是否与蛇身重叠
        4. 如果不重叠，设置食物位置
        """
        max_attempts = 100  # 最大尝试次数，避免无限循环

        for attempt in range(max_attempts):
            # 生成随机网格坐标
            # 范围 ±(GRID//2 - 2)：x 落在 [-260, 260]，与蛇安全区一致。
            # 若用 ±(GRID//2 - 1) 则 x 可达 ±280，而蛇头到 ±280 即触发撞墙
            # （见 collision.CollisionDetector），食物会生成在蛇无法吃到的地方。
            grid_x = random.randint(-constants.GRID_WIDTH // 2 + 2,
                                    constants.GRID_WIDTH // 2 - 2)
            grid_y = random.randint(-constants.GRID_HEIGHT // 2 + 2,
                                    constants.GRID_HEIGHT // 2 - 2)

            # 转换为像素坐标
            x = grid_x * constants.GRID_SIZE
            y = grid_y * constants.GRID_SIZE

            # 检查是否与蛇身重叠
            if (x, y) not in occupied_positions:
                self.position = (x, y)
                self.is_active = True
                return True

        # 如果多次尝试都失败，返回False
        self.is_active = False
        return False

    def get_position(self):
        """获取食物位置"""
        return self.position

    def check_collision(self, snake_head_position):
        """
        检查是否被蛇头吃掉
        参数：
            snake_head_position: 蛇头位置 (x, y)
        返回：
            bool: 是否发生碰撞
        算法：计算蛇头与食物的距离，小于网格大小的一半则认为碰撞
        """
        if not self.is_active:
            return False

        head_x, head_y = snake_head_position
        food_x, food_y = self.position

        # 计算欧几里得距离
        distance = ((head_x - food_x) ** 2 + (head_y - food_y) ** 2) ** 0.5

        # 如果距离小于网格大小的一半，认为发生碰撞
        return distance < constants.GRID_SIZE / 2

    def reset(self):
        """重置食物"""
        self.position = (0, 0)
        self.is_active = False