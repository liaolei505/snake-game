"""
食物类单元测试
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from game.food import Food
from config import constants


class TestFood(unittest.TestCase):
    """食物类测试"""

    def setUp(self):
        """测试前准备"""
        self.food = Food()

    def test_initial_state(self):
        """测试初始状态"""
        self.assertEqual(self.food.position, (0, 0))
        self.assertFalse(self.food.is_active)

    def test_generate_food(self):
        """测试生成食物"""
        occupied_positions = [(0, 0), (20, 0), (40, 0)]
        result = self.food.generate(occupied_positions)

        # 应该成功生成食物
        self.assertTrue(result)
        self.assertTrue(self.food.is_active)

        # 食物位置不应该在占用位置中
        self.assertNotIn(self.food.position, occupied_positions)

    def test_check_collision(self):
        """测试碰撞检测"""
        # 设置食物位置
        self.food.position = (100, 100)
        self.food.is_active = True

        # 测试碰撞（距离小于网格大小的一半）
        snake_head = (100, 100)
        self.assertTrue(self.food.check_collision(snake_head))

        # 测试非碰撞（距离大于网格大小的一半）
        snake_head = (200, 200)
        self.assertFalse(self.food.check_collision(snake_head))

    def test_reset(self):
        """测试重置"""
        self.food.position = (100, 100)
        self.food.is_active = True
        self.food.reset()

        self.assertEqual(self.food.position, (0, 0))
        self.assertFalse(self.food.is_active)


if __name__ == '__main__':
    unittest.main()