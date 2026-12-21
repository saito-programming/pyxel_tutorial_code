from dataclasses import dataclass, field


@dataclass
class Camera:
    """ワールド境界内でスクロールを制御するカメラオブジェクト。"""

    screen_size: tuple[int, int]
    world_size: tuple[int, int]
    x: int = field(default=0, init=False)
    y: int = field(default=0, init=False)

    @property
    def width(self) -> int:
        return self.screen_size[0]

    @property
    def height(self) -> int:
        return self.screen_size[1]

    @property
    def world_width(self) -> int:
        return self.world_size[0]

    @property
    def world_height(self) -> int:
        return self.world_size[1]

    def follow(
        self, target_x: int, target_y: int, target_w: int, target_h: int
    ) -> None:
        """対象の中心が画面中央に来るようにカメラ座標を更新する。"""
        raw_x = target_x + target_w // 2 - self.width // 2
        raw_y = target_y + target_h // 2 - self.height // 2

        max_x = max(0, self.world_width - self.width)
        max_y = max(0, self.world_height - self.height)

        self.x = max(0, min(raw_x, max_x))
        self.y = max(0, min(raw_y, max_y))

    def world_to_screen(self, world_x: int, world_y: int) -> tuple[int, int]:
        """ワールド座標をカメラ基準の画面座標へ変換する。"""
        return world_x - self.x, world_y - self.y
