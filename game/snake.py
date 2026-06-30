"""
蛇类模块
"""
from config import constants


class Snake:
    """
    蛇类
    管理蛇的位置、方向、身体段
    """

    def __init__(self, initial_length=constants.INITIAL_SNAKE_LENGTH):
        # 蛇身段列表，每个元素是(x, y)坐标
        self.segments = []

        # 方向控制
        self.direction = "right"          # 当前移动方向
        self.next_direction = "right"     # 下一帧方向

        # 初始化蛇
        self._initialize(initial_length)

    def _initialize(self, length):
        """
        初始化蛇身
        参数：
            length: 蛇的初始长度
        """
        self.segments.clear()

        # 蛇头朝移动方向：默认向右，故蛇头放在最右端、身体向左排列。
        # 这样 move() 时新蛇头延伸到身体前方，不会第一帧就撞上自己的第二段。
        # （旧实现把蛇头放在最左端，向右移动时新蛇头=(0,0) 正好压在原第二段上，
        #  立即触发自碰撞 → 一启动就 Game Over。）
        start_x = constants.GRID_SIZE * (length - 1) // 2
        start_y = 0

        # 创建初始蛇身（从右往左，segments[0] 是蛇头）
        for i in range(length):
            x = start_x - i * constants.GRID_SIZE
            self.segments.append((x, start_y))

    def move(self):
        """
        移动蛇
        算法：
        1. 根据当前方向计算新的蛇头位置
        2. 将新蛇头插入到列表开头
        3. 移除列表最后一个元素（蛇尾）
        """
        # 更新方向
        self.direction = self.next_direction

        # 获取当前蛇头位置
        head_x, head_y = self.segments[0]

        # 计算新蛇头位置
        dx, dy = constants.DIRECTIONS[self.direction]
        new_head_x = head_x + dx * constants.GRID_SIZE
        new_head_y = head_y + dy * constants.GRID_SIZE

        # 插入新蛇头
        self.segments.insert(0, (new_head_x, new_head_y))

        # 返回被移除的蛇尾位置（用于渲染优化）
        return self.segments.pop()

    def change_direction(self, new_direction):
        """
        改变移动方向
        参数：
            new_direction: 新方向 ("up", "down", "left", "right")
        约束：不能直接反向移动
        """
        # 验证方向有效性
        if new_direction not in constants.DIRECTIONS:
            raise ValueError(f"无效的方向: {new_direction}")

        # 检查是否尝试反向移动
        if new_direction == constants.OPPOSITE_DIRECTIONS.get(self.direction):
            return  # 忽略反向移动

        # 更新下一帧方向
        self.next_direction = new_direction

    def grow(self):
        """
        增长蛇身
        算法：在蛇尾添加一个新段，位置与当前蛇尾相同
        """
        if self.segments:
            tail_x, tail_y = self.segments[-1]
            self.segments.append((tail_x, tail_y))

    def get_head_position(self):
        """获取蛇头位置"""
        return self.segments[0] if self.segments else (0, 0)

    def get_body_positions(self):
        """获取所有身体段位置（不包括蛇头）"""
        return self.segments[1:] if len(self.segments) > 1 else []

    def get_all_positions(self):
        """获取所有段位置"""
        return self.segments.copy()

    def get_length(self):
        """获取蛇的长度"""
        return len(self.segments)

    def reset(self):
        """重置蛇"""
        self._initialize(constants.INITIAL_SNAKE_LENGTH)
        self.direction = "right"
        self.next_direction = "right"