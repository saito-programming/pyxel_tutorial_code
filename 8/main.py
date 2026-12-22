import pyxel

from camera import Camera

TILE_SIZE = 8

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = TILE_SIZE * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = TILE_SIZE * 8 * 3
WORLD_SIZE_H = TILE_SIZE * 8 * 3

# タイル種別
TILE_NONE = 0
TILE_WALL = 1

TILE_TO_TILETYPE: dict[tuple[int, int], int] = {
    (2, 2): TILE_WALL,
}


def get_tile_type(x: int, y: int) -> int:
    """ワールド座標 (x, y) が属するタイルの種別を返す。"""
    tile = pyxel.tilemaps[0].pget(x // TILE_SIZE, y // TILE_SIZE)
    return TILE_TO_TILETYPE.get(tile, TILE_NONE)


def is_wall_at_pos(x: int, y: int) -> bool:
    """ワールド座標 (x, y) が壁タイルかどうかを返す。"""
    return get_tile_type(x, y) == TILE_WALL


def is_wall_at_rect(x: int, y: int, w: int, h: int) -> bool:
    """矩形 (x, y, w, h) の四隅・辺が壁タイルに重なるかを返す。"""
    points = (
        (x, y),
        (x + w - 1, y),
        (x, y + h - 1),
        (x + w - 1, y + h - 1),
    )
    for px, py in points:
        if is_wall_at_pos(px, py):
            return True
    return False


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。"""

    def __init__(self) -> None:
        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 10
        self.sprite_y = 10

        self.camera = Camera(
            screen_size=(SCREEN_SIZE_W, SCREEN_SIZE_H),
            world_size=(WORLD_SIZE_W, WORLD_SIZE_H),
        )

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        next_x = self.sprite_x
        next_y = self.sprite_y

        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            next_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < WORLD_SIZE_W - self.sprite_w:
            next_x += 1

        # 壁判定 予定する箇所に壁がなければ移動を許可
        if not is_wall_at_rect(next_x, self.sprite_y, self.sprite_w, self.sprite_h):
            self.sprite_x = next_x

        if pyxel.btn(pyxel.KEY_UP) and self.sprite_y > 0:
            next_y -= 1
        if pyxel.btn(pyxel.KEY_DOWN) and self.sprite_y < WORLD_SIZE_H - self.sprite_h:
            next_y += 1

        # 壁判定 予定する箇所に壁がなければ移動を許可
        if not is_wall_at_rect(self.sprite_x, next_y, self.sprite_w, self.sprite_h):
            self.sprite_y = next_y

        self.camera.follow(
            self.sprite_x,
            self.sprite_y,
            self.sprite_w,
            self.sprite_h,
        )

    def draw(self) -> None:
        pyxel.cls(0)
        pyxel.bltm(
            0,
            0,
            0,
            self.camera.x,
            self.camera.y,
            self.camera.width,
            self.camera.height,
            0,
        )

        screen_x, screen_y = self.camera.world_to_screen((self.sprite_x, self.sprite_y))
        pyxel.blt(
            screen_x,
            screen_y,
            0,
            16,
            0,
            self.sprite_w,
            self.sprite_h,
            0,
        )


GameController()
