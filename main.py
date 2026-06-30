#!/usr/bin/env python3
"""
贪吃蛇游戏主程序入口
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game.engine import GameEngine
from config import constants


def main():
    """主函数"""
    print("贪吃蛇游戏")
    print("=" * 30)
    print("游戏控制:")
    print("  方向键 - 控制蛇的移动")
    print("  R键   - 重新开始游戏")
    print("  Q键   - 退出游戏")
    print("=" * 30)

    try:
        # 创建游戏引擎并启动
        engine = GameEngine()
        engine.start()

    except KeyboardInterrupt:
        print("\n游戏被用户中断")
    except Exception as e:
        print(f"游戏运行出错: {e}")
        sys.exit(1)

    print("游戏结束，谢谢游玩！")


if __name__ == "__main__":
    main()