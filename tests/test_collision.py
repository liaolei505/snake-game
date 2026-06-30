"""
碰撞检测单元测试
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from game.collision import CollisionDetector
from config import constants


class TestCollisionDetector(unittest.TestCase):
    """碰撞检测器测试"""

    def setUp(self):
        """测试前准备"""
        self.collision_detector = CollisionDetector()

    def test_wall_collision(self):
        """测试墙壁碰撞检测"""
        # 测试边界内位置（不应该碰撞）
        inside_position = (0, 0)
        self.assertFalse(self.collision_detector.check_wall_collision(inside_position))

        # 测试左边界外位置（应该碰撞）
        left_outside = (-constants.SCREEN_WIDTH // 2, 0)
        self.assertTrue(self.collision_detector.check_wall_collision(left_outside))

        # 测试右边界外位置（应该碰撞）
        right_outside = (constants.SCREEN_WIDTH // 2, 0)
        self.assertTrue(self.collision_detector.check_wall_collision(right_outside))

        # 测试上边界外位置（应该碰撞）
        top_outside = (0, constants.SCREEN_HEIGHT // 2)
        self.assertTrue(self.collision_detector.check_wall_collision(top_outside))

        # 测试下边界外位置（应该碰撞）
        bottom_outside = (0, -constants.SCREEN_HEIGHT // 2)
        self.assertTrue(self.collision_detector.check_wall_collision(bottom_outside))

    def test_self_collision(self):
        """测试自身碰撞检测"""
        head_position = (100, 100)

        # 测试无碰撞情况
        body_positions = [(0, 0), (20, 0), (40, 0)]
        self.assertFalse(self.collision_detector.check_self_collision(head_position, body_positions))

        # 测试有碰撞情况
        body_positions = [(0, 0), (100, 100), (40, 0)]  # 包含与蛇头相同的位置
        self.assertTrue(self.collision_detector.check_self_collision(head_position, body_positions))

    def test_food_collision(self):
        """测试食物碰撞检测"""
        # 测试碰撞情况（位置相同）
        head_position = (100, 100)
        food_position = (100, 100)
        self.assertTrue(self.collision_detector.check_food_collision(head_position, food_position))

        # 测试非碰撞情况（位置不同）
        head_position = (100, 100)
        food_position = (200, 200)
        self.assertFalse(self.collision_detector.check_food_collision(head_position, food_position))

        # 测试接近但不完全相等的情况（在容差范围内）
        head_position = (100, 100)
        food_position = (105, 105)  # 距离小于网格大小的一半
        self.assertTrue(self.collision_detector.check_food_collision(head_position, food_position))


if __name__ == '__main__':
    unittest.main()