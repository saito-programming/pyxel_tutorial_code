import pyxel

from camera import Camera

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = 8 * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = 8 * 8 * 3
WORLD_SIZE_H = 8 * 8 * 3


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。

    `Camera` インスタンスを使ってワールド境界内のスクロールと座標変換を管理し、
    スプライトの移動に追従させて描画する。

    Attributes:
        sprite_w: 操作対象スプライトの幅（ピクセル単位）。
        sprite_h: 操作対象スプライトの高さ（ピクセル単位）。
        sprite_x: ワールド座標系におけるスプライトの現在X座標（左上が原点）。
        sprite_y: ワールド座標系におけるスプライトの現在Y座標（左上が原点）。
        camera: タイルマップの切り出し位置と座標変換を担うカメラオブジェクト。
    """

    def __init__(self) -> None:
        """スプライト初期値とカメラを生成し、Pyxelの初期化からメインループ開始まで行う。

        `main.pyxres` を読み込んだ後、`pyxel.run()` で更新・描画ループへ遷移する。

        Returns:
            None
        """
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
        """毎フレーム呼ばれる更新処理。

        十字キー入力に応じてワールド座標系でのスプライト位置を1pxずつ更新し、
        ワールド範囲（0〜WORLD_SIZE_W/H）内に制限する。その後、スプライト中心が
        画面中央に来るようカメラ位置を更新する。

        Returns:
            None
        """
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
        """毎フレーム呼ばれる描画処理。

        画面クリア後、カメラの現在位置と画面サイズを基準にタイルマップ0を描画し、
        その上に `Camera.world_to_screen()` で変換した画面座標へイメージバンク0の
        `(16, 0, sprite_w, sprite_h)` を描画する（カラー0を透過）。

        Returns:
            None
        """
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
