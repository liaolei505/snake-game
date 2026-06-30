"""
分数管理单元测试
"""
import sys
import os
import tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from game.score import ScoreManager
from config import constants


class TestScoreManager(unittest.TestCase):
    """分数管理器测试"""

    def setUp(self):
        """测试前准备"""
        # 创建临时文件用于测试
        self.temp_dir = tempfile.mkdtemp()
        self.original_high_score_file = constants.HIGH_SCORE_FILE

        # 临时修改高分文件路径
        import game.score as score_module
        score_module.constants.HIGH_SCORE_FILE = os.path.join(self.temp_dir, "test_high_score.txt")

        self.score_manager = ScoreManager()

    def tearDown(self):
        """测试后清理"""
        # 恢复原始的高分文件路径
        import game.score as score_module
        score_module.constants.HIGH_SCORE_FILE = self.original_high_score_file

        # 清理临时文件
        import shutil
        shutil.rmtree(self.temp_dir)

    def test_initial_score(self):
        """测试初始分数"""
        self.assertEqual(self.score_manager.current_score, 0)
        self.assertEqual(self.score_manager.high_score, 0)

    def test_increase_score(self):
        """测试增加分数"""
        # 增加默认分数
        new_score = self.score_manager.increase()
        self.assertEqual(new_score, constants.FOOD_SCORE)
        self.assertEqual(self.score_manager.current_score, constants.FOOD_SCORE)

        # 增加指定分数
        new_score = self.score_manager.increase(20)
        self.assertEqual(new_score, constants.FOOD_SCORE + 20)
        self.assertEqual(self.score_manager.current_score, constants.FOOD_SCORE + 20)

    def test_reset_score(self):
        """测试重置分数"""
        self.score_manager.increase(50)
        self.score_manager.reset()
        self.assertEqual(self.score_manager.current_score, 0)

    def test_update_high_score(self):
        """测试更新最高分"""
        # 第一次更新（当前分数 > 最高分）
        self.score_manager.increase(50)
        self.assertTrue(self.score_manager.update_high_score())
        self.assertEqual(self.score_manager.high_score, 50)

        # 第二次更新（当前分数 < 最高分）
        self.score_manager.reset()
        self.score_manager.increase(30)
        self.assertFalse(self.score_manager.update_high_score())
        self.assertEqual(self.score_manager.high_score, 50)  # 应该保持50

        # 第三次更新（当前分数 > 最高分）
        self.score_manager.increase(30)  # 现在总分60
        self.assertTrue(self.score_manager.update_high_score())
        self.assertEqual(self.score_manager.high_score, 60)

    def test_get_display_text(self):
        """测试获取显示文本"""
        self.score_manager.increase(30)
        self.score_manager.high_score = 50
        display_text = self.score_manager.get_display_text()
        self.assertIn("分数: 30", display_text)
        self.assertIn("最高分: 50", display_text)

    def test_get_game_over_text(self):
        """测试获取游戏结束文本"""
        self.score_manager.increase(45)
        game_over_text = self.score_manager.get_game_over_text()
        self.assertIn("游戏结束! 最终分数: 45", game_over_text)


if __name__ == '__main__':
    unittest.main()