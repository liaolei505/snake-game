"""
碰撞检测模块
"""
from config import constants


class CollisionDetector:
    """
    碰撞检测器
    处理所有碰撞检测逻辑
    """

    def __init__(self):
        # 游戏边界（像素坐标）
        self.left_boundary = -constants.SCREEN_WIDTH // 2 + constants.GRID_SIZE
        self.right_boundary = constants.SCREEN_WIDTH // 2 - constants.GRID_SIZE
        self.top_boundary = constants.SCREEN_HEIGHT // 2 - constants.GRID_SIZE
        self.bottom_boundary = -constants.SCREEN_HEIGHT // 2 + constants.GRID_SIZE

    def check_wall_collision(self, position):
        """
        检查是否撞墙
        参数：
            position: 要检查的位置 (x, y)
        返回：
            bool: 是否发生碰撞
        """
        x, y = position
        return (x <= self.left_boundary or
                x >= self.right_boundary or
                y >= self.top_boundary or
                y <= self.bottom_boundary)

    def check_self_collision(self, head_position, body_positions):
        """
        检查是否撞到自己
        参数：
            head_position: 蛇头位置 (x, y)
            body_positions: 身体段位置列表 [(x1, y1), (x2, y2), ...]
        返回：
            bool: 是否发生碰撞
        算法：检查蛇头是否与任何身体段重叠
        """
        for body_pos in body_positions:
            if self._positions_equal(head_position, body_pos):
                return True
        return False

    def check_food_collision(self, head_position, food_position):
        """
        检查是否吃到食物
        参数：
            head_position: 蛇头位置 (x, y)
            food_position: 食物位置 (x, y)
        返回：
            bool: 是否发生碰撞
        """
        return self._positions_equal(head_position, food_position)

    def _positions_equal(self, pos1, pos2):
        """
        检查两个位置是否相等（考虑网格对齐）
        参数：
            pos1, pos2: 两个位置 (x, y)
        返回：
            bool: 位置是否相等
        """
        x1, y1 = pos1
        x2, y2 = pos2
        return abs(x1 - x2) < constants.GRID_SIZE / 2 and \
               abs(y1 - y2) < constants.GRID_SIZE / 2