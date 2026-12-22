"""Pyxelを用いたタイルマップベースの2D移動・カメラ追従コントローラー。"""

import pyxel

from camera import Camera
from gravity import Gravity
from tilemap import TileMap

TILE_SIZE = 8

SCREEN_SIZE_W = TILE_SIZE * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = TILE_SIZE * 8 * 3
WORLD_SIZE_H = TILE_SIZE * 8 * 3


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。"""

    def __init__(self) -> None:
        """スプライト初期値、タイルマップ、カメラ、重力を初期化する。"""
        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x: float = 10.0
        self.sprite_y: float = 10.0

        self.tilemap = TileMap(tilemap_index=0, tile_size=TILE_SIZE)
        self.camera = Camera(
            screen_size=(SCREEN_SIZE_W, SCREEN_SIZE_H),
            world_size=(WORLD_SIZE_W, WORLD_SIZE_H),
        )
        self.gravity = Gravity(acceleration=0.25, max_fall_speed=4.0)

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """入力に応じた左右移動、重力による落下・着地判定、およびカメラ追従を行う。"""
        # 1. 左右移動
        next_x = self.sprite_x
        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            next_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < WORLD_SIZE_W - self.sprite_w:
            next_x += 1

        if not self.tilemap.is_wall_at_rect(
            int(next_x), int(self.sprite_y), self.sprite_w, self.sprite_h
        ):
            self.sprite_x = next_x

        # 2. 重力による落下と着地判定（ジャンプなし）
        vy = self.gravity.step()
        next_y = self.sprite_y + vy

        max_y = WORLD_SIZE_H - self.sprite_h
        if next_y >= max_y:
            self.sprite_y = float(max_y)
            self.gravity.land()
        elif not self.tilemap.is_wall_at_rect(
            int(self.sprite_x), int(next_y), self.sprite_w, self.sprite_h
        ):
            self.sprite_y = next_y
            self.gravity.set_airborne()
        else:
            # 壁（床）に衝突したら着地扱い
            self.gravity.land()

        # 3. カメラ追従
        self.camera.follow(
            int(self.sprite_x),
            int(self.sprite_y),
            self.sprite_w,
            self.sprite_h,
        )

    def draw(self) -> None:
        """画面をクリアし、タイルマップとスプライトをカメラ基準のスクリーン座標へ描画する。"""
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

        screen_x, screen_y = self.camera.world_to_screen(
            (int(self.sprite_x), int(self.sprite_y))
        )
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
