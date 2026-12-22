"""2Dアクション向けの重力・落下速度管理クラス。"""


class Gravity:
    """垂直方向の速度（vy）と落下・着地状態を管理するクラス。"""

    def __init__(
        self,
        acceleration: float = 0.25,
        max_fall_speed: float = 4.0,
    ) -> None:
        """重力加速度と終端速度を初期化する。"""
        self.acceleration = acceleration
        self.max_fall_speed = max_fall_speed
        self.vy: float = 0.0
        self.is_grounded: bool = False

    def step(self) -> float:
        """1フレーム分の重力を適用し、更新後の垂直速度を返す。"""
        self.vy = min(self.vy + self.acceleration, self.max_fall_speed)
        return self.vy

    def land(self) -> None:
        """着地時の速度リセットと接地フラグの更新を行う。"""
        self.vy = 0.0
        self.is_grounded = True

    def set_airborne(self) -> None:
        """空中状態へ切り替える。"""
        self.is_grounded = False

    def reset(self) -> None:
        """速度と接地状態を初期化する。"""
        self.vy = 0.0
        self.is_grounded = False
