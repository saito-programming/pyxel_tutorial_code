"""Pyxelのタイルマップ参照と壁判定を提供するモジュール。"""

import pyxel

TILE_NONE = 0
TILE_WALL = 1

DEFAULT_TILE_TO_TILETYPE: dict[tuple[int, int], int] = {
    (2, 2): TILE_WALL,
}


class TileMap:
    """タイルマップの種別取得および矩形・座標単位の壁判定を行うクラス。

    Attributes:
        tilemap_index: 参照するPyxelタイルマップの番号。
        tile_size: 1タイルのピクセルサイズ。
        tile_to_tiletype: タイル座標 `(tx, ty)` からタイル種別定数への対応表。
    """

    def __init__(
        self,
        tilemap_index: int = 0,
        tile_size: int = 8,
        tile_to_tiletype: dict[tuple[int, int], int] | None = None,
    ) -> None:
        """タイルマップ番号・タイルサイズ・種別対応表を初期化する。

        Args:
            tilemap_index: 参照するPyxelタイルマップの番号。
            tile_size: 1タイルのピクセルサイズ。
            tile_to_tiletype: タイル座標と種別の対応表。None の場合は既定値のコピーを使用。
        """
        self.tilemap_index = tilemap_index
        self.tile_size = tile_size
        self.tile_to_tiletype = (
            DEFAULT_TILE_TO_TILETYPE.copy()
            if tile_to_tiletype is None
            else tile_to_tiletype
        )

    def get_tile_type(self, x: int, y: int) -> int:
        """ワールド座標 (x, y) が属するタイルの種別を返す。

        Args:
            x: ワールドX座標（px）。
            y: ワールドY座標（px）。

        Returns:
            対応するタイル種別定数（`TILE_NONE` または `TILE_WALL`）。
        """
        tile = pyxel.tilemaps[self.tilemap_index].pget(
            x // self.tile_size,
            y // self.tile_size,
        )
        return self.tile_to_tiletype.get(tile, TILE_NONE)

    def is_wall_at_pos(self, x: int, y: int) -> bool:
        """ワールド座標 (x, y) が壁タイルかどうかを返す。

        Args:
            x: ワールドX座標（px）。
            y: ワールドY座標（px）。

        Returns:
            壁タイルなら True、そうでなければ False。
        """
        return self.get_tile_type(x, y) == TILE_WALL

    def is_wall_at_rect(self, x: int, y: int, w: int, h: int) -> bool:
        """矩形 (x, y, w, h) の四隅が壁タイルに重なるかを返す。

        Args:
            x: 矩形左上のワールドX座標（px）。
            y: 矩形左上のワールドY座標（px）。
            w: 矩形の横幅（px）。
            h: 矩形の高さ（px）。

        Returns:
            四隅のいずれかが壁タイルに重なるなら True、そうでなければ False。
        """
        points = (
            (x, y),
            (x + w - 1, y),
            (x, y + h - 1),
            (x + w - 1, y + h - 1),
        )
        for px, py in points:
            if self.is_wall_at_pos(px, py):
                return True
        return False
