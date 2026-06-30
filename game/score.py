"""
分数管理模块
"""
import os
from config import constants


class ScoreManager:
    """
    分数管理器
    处理分数相关逻辑，包括最高分持久化
    """

    def __init__(self):
        self.current_score = 0
        self.high_score = 0
        self._load_high_score()

    def increase(self, points=constants.FOOD_SCORE):
        """增加分数"""
        self.current_score += points
        return self.current_score

    def reset(self):
        """重置当前分数"""
        self.current_score = 0

    def update_high_score(self):
        """更新最高分"""
        if self.current_score > self.high_score:
            self.high_score = self.current_score
            self._save_high_score()
            return True
        return False

    def _load_high_score(self):
        """从文件加载最高分"""
        try:
            if os.path.exists(constants.HIGH_SCORE_FILE):
                with open(constants.HIGH_SCORE_FILE, 'r') as f:
                    content = f.read().strip()
                    if content.isdigit():
                        self.high_score = int(content)
        except (IOError, ValueError):
            # 文件读取失败时使用默认值
            self.high_score = 0

    def _save_high_score(self):
        """保存最高分到文件"""
        try:
            with open(constants.HIGH_SCORE_FILE, 'w') as f:
                f.write(str(self.high_score))
        except IOError:
            # 保存失败，忽略错误
            pass

    def get_display_text(self):
        """获取显示文本"""
        return f"分数: {self.current_score}  最高分: {self.high_score}"

    def get_game_over_text(self):
        """获取游戏结束文本"""
        return f"游戏结束! 最终分数: {self.current_score}"