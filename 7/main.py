import pyxel

from camera import Camera

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = 8 * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = 8 * 8 * 3
WORLD_SIZE_H = 8 * 8 * 3


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。"""

    def __init__(self) -> None:
        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 10
        self.sprite_y = 10

        self.camera = Camera(
            x=0,
            y=0,
            width=SCREEN_SIZE_W,
            height=SCREEN_SIZE_H,
            world_width=WORLD_SIZE_W,
            world_height=WORLD_SIZE_H,
        )

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            self.sprite_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < WORLD_SIZE_W - self.sprite_w:
            self.sprite_x += 1
        if pyxel.btn(pyxel.KEY_UP) and self.sprite_y > 0:
            self.sprite_y -= 1
        if pyxel.btn(pyxel.KEY_DOWN) and self.sprite_y < WORLD_SIZE_H - self.sprite_h:
            self.sprite_y += 1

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

        screen_x, screen_y = self.camera.world_to_screen(self.sprite_x, self.sprite_y)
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
