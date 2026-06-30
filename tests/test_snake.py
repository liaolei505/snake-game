"""
蛇类单元测试
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from game.snake import Snake
from config import constants


class TestSnake(unittest.TestCase):
    """蛇类测试"""

    def setUp(self):
        """测试前准备"""
        self.snake = Snake()

    def test_initialization(self):
        """测试初始化"""
        self.assertEqual(len(self.snake.segments), constants.INITIAL_SNAKE_LENGTH)
        self.assertEqual(self.snake.direction, "right")
        self.assertEqual(self.snake.next_direction, "right")

    def test_move_right(self):
        """测试向右移动"""
        initial_head = self.snake.get_head_position()
        self.snake.move()
        new_head = self.snake.get_head_position()

        # 检查是否向右移动了一个网格
        self.assertEqual(new_head[0], initial_head[0] + constants.GRID_SIZE)
        self.assertEqual(new_head[1], initial_head[1])

    def test_change_direction(self):
        """测试改变方向"""
        self.snake.change_direction("up")
        self.assertEqual(self.snake.next_direction, "up")

    def test_prevent_opposite_direction(self):
        """测试防止反向移动"""
        # 初始方向是right，尝试向左移动应该被忽略
        self.snake.change_direction("left")
        self.assertEqual(self.snake.next_direction, "right")  # 应该保持原方向

    def test_grow(self):
        """测试增长蛇身"""
        initial_length = self.snake.get_length()
        self.snake.grow()
        self.assertEqual(self.snake.get_length(), initial_length + 1)

    def test_reset(self):
        """测试重置"""
        self.snake.grow()
        self.snake.change_direction("up")
        self.snake.reset()

        self.assertEqual(self.snake.get_length(), constants.INITIAL_SNAKE_LENGTH)
        self.assertEqual(self.snake.direction, "right")
        self.assertEqual(self.snake.next_direction, "right")


if __name__ == '__main__':
    unittest.main()