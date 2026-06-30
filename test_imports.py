#!/usr/bin/env python3
"""
测试所有模块导入
"""
import sys
import os

def test_module_imports():
    """测试所有核心模块导入"""
    modules_to_test = [
        'config.constants',
        'game.state',
        'game.snake',
        'game.food',
        'game.collision',
        'game.score',
        'game.ui',
        'game.engine'
    ]

    print("测试模块导入...")
    print("=" * 50)

    success_count = 0
    failure_count = 0

    for module_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {module_name} 导入成功")
            success_count += 1
        except Exception as e:
            print(f"✗ {module_name} 导入失败: {e}")
            failure_count += 1

    print("=" * 50)
    print(f"总计: {len(modules_to_test)} 个模块")
    print(f"成功: {success_count}")
    print(f"失败: {failure_count}")

    return failure_count == 0

def test_class_instantiation():
    """测试类实例化"""
    print("\n测试类实例化...")
    print("=" * 50)

    success_count = 0
    failure_count = 0

    try:
        from config import constants
        print(f"✓ 常量模块加载成功")
        success_count += 1
    except Exception as e:
        print(f"✗ 常量模块加载失败: {e}")
        failure_count += 1

    # 测试游戏状态类
    try:
        from game.state import GameState
        state = GameState()
        print(f"✓ GameState 实例化成功")
        success_count += 1
    except Exception as e:
        print(f"✗ GameState 实例化失败: {e}")
        failure_count += 1

    # 测试蛇类
    try:
        from game.snake import Snake
        snake = Snake()
        print(f"✓ Snake 实例化成功")
        success_count += 1
    except Exception as e:
        print(f"✗ Snake 实例化失败: {e}")
        failure_count += 1

    # 测试食物类
    try:
        from game.food import Food
        food = Food()
        print(f"✓ Food 实例化成功")
        success_count += 1
    except Exception as e:
        print(f"✗ Food 实例化失败: {e}")
        failure_count += 1

    print("=" * 50)
    print(f"成功: {success_count}")
    print(f"失败: {failure_count}")

    return failure_count == 0

def main():
    """主函数"""
    print("贪吃蛇游戏 - 模块导入测试")
    print("=" * 50)

    # 添加当前目录到Python路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, current_dir)

    # 测试模块导入
    import_success = test_module_imports()

    # 测试类实例化
    instantiation_success = test_class_instantiation()

    # 总结
    print("\n" + "=" * 50)
    print("测试总结:")
    print(f"模块导入: {'通过' if import_success else '失败'}")
    print(f"类实例化: {'通过' if instantiation_success else '失败'}")

    overall_success = import_success and instantiation_success
    print(f"总体结果: {'通过' if overall_success else '失败'}")

    return 0 if overall_success else 1

if __name__ == "__main__":
    sys.exit(main())