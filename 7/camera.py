class Camera:
    """ワールド境界内でスクロールを制御するカメラオブジェクト。

    対象スプライトの矩形に合わせてタイルマップの切り出し位置（カメラ座標）を
    算出し、ワールド境界を超えないようにクランプする。また、ワールド座標から
    カメラ基準の画面座標へ変換する機能を提供する。

    Attributes:
        screen_size: 画面寸法 ``(width, height)``（ピクセル単位）。
        world_size: ワールド寸法 ``(world_width, world_height)``（ピクセル単位）。
        x: タイルマップ切り出し開始X座標（ワールド座標系、左上が原点）。
        y: タイルマップ切り出し開始Y座標（ワールド座標系、左上が原点）。
    """

    def __init__(
        self,
        screen_size: tuple[int, int],
        world_size: tuple[int, int],
    ) -> None:
        """画面サイズとワールドサイズを登録し、カメラ座標を初期化する。

        Args:
            screen_size: 画面寸法 ``(width, height)``（ピクセル単位）。
            world_size: ワールド寸法 ``(world_width, world_height)``（ピクセル単位）。

        Returns:
            None
        """
        self.screen_size = screen_size
        self.world_size = world_size
        self.x = 0
        self.y = 0

    @property
    def width(self) -> int:
        """画面の幅（ピクセル単位）を返す。"""
        return self.screen_size[0]

    @property
    def height(self) -> int:
        """画面の高さ（ピクセル単位）を返す。"""
        return self.screen_size[1]

    @property
    def world_width(self) -> int:
        """ワールドの幅（ピクセル単位）を返す。"""
        return self.world_size[0]

    @property
    def world_height(self) -> int:
        """ワールドの高さ（ピクセル単位）を返す。"""
        return self.world_size[1]

    def follow(
        self, target_x: int, target_y: int, target_w: int, target_h: int
    ) -> None:
        """対象の中心が画面中央に来るようにカメラ座標を更新する。

        ワールドサイズが画面サイズより小さい場合は最大スクロール量を0とし、
        境界外へはみ出さないように ``x`` と ``y`` を制限する。

        Args:
            target_x: 対象矩形の左上X座標（ワールド座標系）。
            target_y: 対象矩形の左上Y座標（ワールド座標系）。
            target_w: 対象矩形の幅（ピクセル単位）。
            target_h: 対象矩形の高さ（ピクセル単位）。

        Returns:
            None
        """
        raw_x = target_x + target_w // 2 - self.width // 2
        raw_y = target_y + target_h // 2 - self.height // 2

        max_x = max(0, self.world_width - self.width)
        max_y = max(0, self.world_height - self.height)

        self.x = max(0, min(raw_x, max_x))
        self.y = max(0, min(raw_y, max_y))

    def world_to_screen(self, pos: tuple[int, int]) -> tuple[int, int]:
        """ワールド座標をカメラ基準の画面座標へ変換する。

        Args:
            pos: 変換対象のワールド座標 ``(x, y)``。

        Returns:
            カメラ位置を差し引いた画面座標 ``(screen_x, screen_y)``。
        """
        return pos[0] - self.x, pos[1] - self.y
