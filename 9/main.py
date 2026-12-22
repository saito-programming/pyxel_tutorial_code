"""Pyxelを用いたタイルマップベースの2D移動・カメラ追従コントローラー。"""

import pyxel

from camera import Camera
from tilemap import TileMap

TILE_SIZE = 8

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = TILE_SIZE * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = TILE_SIZE * 8 * 3
WORLD_SIZE_H = TILE_SIZE * 8 * 3


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。

    Attributes:
        sprite_w: スプライトの横幅（px）。
        sprite_h: スプライトの高さ（px）。
        sprite_x: スプライトの現在X座標（ワールド座標系）。
        sprite_y: スプライトの現在Y座標（ワールド座標系）。
        tilemap: 壁判定とタイル参照を行うTileMapインスタンス。
        camera: スプライトを追従し表示領域を管理するCameraインスタンス。
    """

    def __init__(self) -> None:
        """スプライト初期値、タイルマップ、カメラを初期化し、Pyxelのメインループを開始する。"""
        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 10
        self.sprite_y = 10

        self.tilemap = TileMap(tilemap_index=0, tile_size=TILE_SIZE)
        self.camera = Camera(
            screen_size=(SCREEN_SIZE_W, SCREEN_SIZE_H),
            world_size=(WORLD_SIZE_W, WORLD_SIZE_H),
        )

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """入力に応じた移動候補の算出、壁判定後の座標更新、およびカメラ追従を行う。"""
        next_x = self.sprite_x
        next_y = self.sprite_y

        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            next_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < WORLD_SIZE_W - self.sprite_w:
            next_x += 1

        # 壁判定 予定する箇所に壁がなければ移動を許可
        if not self.tilemap.is_wall_at_rect(
            next_x, self.sprite_y, self.sprite_w, self.sprite_h
        ):
            self.sprite_x = next_x

        if pyxel.btn(pyxel.KEY_UP) and self.sprite_y > 0:
            next_y -= 1
        if pyxel.btn(pyxel.KEY_DOWN) and self.sprite_y < WORLD_SIZE_H - self.sprite_h:
            next_y += 1

        # 壁判定 予定する箇所に壁がなければ移動を許可
        if not self.tilemap.is_wall_at_rect(
            self.sprite_x, next_y, self.sprite_w, self.sprite_h
        ):
            self.sprite_y = next_y

        self.camera.follow(
            self.sprite_x,
            self.sprite_y,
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
