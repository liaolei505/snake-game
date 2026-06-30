"""
游戏引擎模块
"""
from .state import GameState
from .snake import Snake
from .food import Food
from .collision import CollisionDetector
from .score import ScoreManager
from .ui import UIManager


class GameEngine:
    """
    游戏引擎
    控制游戏整体流程，协调各模块工作
    """

    def __init__(self):
        # 初始化游戏组件
        self.game_state = GameState()
        self.snake = Snake()
        self.food = Food()
        self.collision_detector = CollisionDetector()
        self.score_manager = ScoreManager()
        self.ui_manager = UIManager()

        # 游戏循环控制
        self.is_running = False

    def start(self):
        """启动游戏"""
        try:
            # 初始化UI
            self.ui_manager.initialize()

            # 绑定键盘事件
            self.ui_manager.bind_keyboard(
                on_up=self._on_up,
                on_down=self._on_down,
                on_left=self._on_left,
                on_right=self._on_right,
                on_restart=self._on_restart,
                on_quit=self._on_quit
            )

            # 初始化游戏状态
            self.game_state.start()
            self.is_running = True

            # 生成初始食物
            occupied = self.snake.get_all_positions()
            self.food.generate(occupied)

            # 注册第一帧（之后 _game_step 会递归调度）
            self._schedule_next_frame()

            # 进入 tkinter 事件循环：保持窗口、派发 ontimer 和 onkeypress 回调
            self.ui_manager.screen.mainloop()

        except Exception as e:
            print(f"游戏启动失败: {e}")
            self.quit()

    def _schedule_next_frame(self):
        """根据当前速度调度下一帧到 tkinter 事件循环"""
        delay_ms = max(1, int(self.game_state.speed * 1000))
        self.ui_manager.screen.ontimer(self._game_step, delay_ms)

    def _game_step(self):
        """单帧游戏逻辑（替代原来的 while 循环）。

        由 screen.ontimer 在 tkinter 事件循环里调用，
        这样 mainloop 才能同时处理键盘事件。
        """
        # 终止条件：游戏已结束 / 已退出
        if not (self.is_running and self.game_state.is_running):
            if self.game_state.is_game_over:
                self._handle_game_over()
            return  # 停止调度，mainloop 继续等键盘事件（按 R 重启 / 按 Q 退出）

        try:
            if self.game_state.is_paused:
                self._schedule_next_frame()
                return

            self.snake.move()
            head_pos = self.snake.get_head_position()
            self._check_collisions(head_pos)
            self._update_ui()

            # 调度下一帧（节拍完全由 ontimer 控制，不要再 sleep：
            # sleep 会与 ontimer 的 delay 双重计时导致帧率减半，且阻塞
            # mainloop 使键盘事件卡顿）
            self._schedule_next_frame()
        except Exception as e:
            print(f"游戏循环错误: {e}")
            self.quit()

    def _check_collisions(self, head_pos):
        """检测所有碰撞"""
        # 检测墙壁碰撞
        if self.collision_detector.check_wall_collision(head_pos):
            print(f"[死亡] 撞墙: 蛇头={head_pos} 方向={self.snake.direction} "
                  f"长度={self.snake.get_length()}")
            self.game_state.game_over()
            return

        # 检测自身碰撞
        body_positions = self.snake.get_body_positions()
        if self.collision_detector.check_self_collision(head_pos, body_positions):
            print(f"[死亡] 自碰撞: 蛇头={head_pos} 方向={self.snake.direction} "
                  f"长度={self.snake.get_length()} 身体={body_positions}")
            self.game_state.game_over()
            return

        # 检测食物碰撞
        if self.food.check_collision(head_pos):
            # 吃食物逻辑
            self.snake.grow()
            self.game_state.increase_score()
            self.score_manager.increase()

            # 更新最高分
            if self.score_manager.update_high_score():
                self.game_state.update_high_score()

            # 生成新食物
            occupied = self.snake.get_all_positions()
            self.food.generate(occupied)

    def _update_ui(self):
        """更新用户界面"""
        # 绘制蛇
        snake_positions = self.snake.get_all_positions()
        self.ui_manager.draw_snake(snake_positions)

        # 绘制食物
        self.ui_manager.draw_food(self.food.get_position())

        # 更新分数显示
        score_text = self.score_manager.get_display_text()
        self.ui_manager.draw_score(score_text)

        # 刷新画面
        self.ui_manager.update()

    def _handle_game_over(self):
        """处理游戏结束"""
        # 显示游戏结束画面
        game_over_text = self.score_manager.get_game_over_text()
        self.ui_manager.draw_game_over(game_over_text)
        self.ui_manager.update()

    def _on_up(self):
        """上方向键处理"""
        if not self.game_state.is_paused and not self.game_state.is_game_over:
            self.snake.change_direction("up")

    def _on_down(self):
        """下方向键处理"""
        if not self.game_state.is_paused and not self.game_state.is_game_over:
            self.snake.change_direction("down")

    def _on_left(self):
        """左方向键处理"""
        if not self.game_state.is_paused and not self.game_state.is_game_over:
            self.snake.change_direction("left")

    def _on_right(self):
        """右方向键处理"""
        if not self.game_state.is_paused and not self.game_state.is_game_over:
            self.snake.change_direction("right")

    def _on_restart(self):
        """重新开始游戏"""
        if self.game_state.is_game_over:
            self.restart()

    def _on_quit(self):
        """退出游戏"""
        self.quit()

    def restart(self):
        """重新开始游戏（从 onkeypress 回调里调用，mainloop 正在跑）"""
        # 重置游戏组件
        self.game_state.restart()
        self.snake.reset()
        self.food.reset()
        self.score_manager.reset()

        # 生成新食物
        occupied = self.snake.get_all_positions()
        self.food.generate(occupied)

        # 隐藏游戏结束画面
        self.ui_manager.hide_game_over()

        # 重新启动游戏循环（不需要再调 mainloop）
        self.is_running = True
        self._schedule_next_frame()

    def quit(self):
        """退出游戏"""
        self.is_running = False
        self.ui_manager.cleanup()