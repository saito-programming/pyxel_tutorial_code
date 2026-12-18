import pyxel

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = 8 * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。

    Attributes:
        sprite_w: 操作対象スプライトの幅（ピクセル単位）。
        sprite_h: 操作対象スプライトの高さ（ピクセル単位）。
        sprite_x: 操作対象スプライトの現在X座標（画面左上が原点）。
        sprite_y: 操作対象スプライトの現在Y座標（画面左上が原点）。
    """

    def __init__(self) -> None:
        """Pyxelの初期化、リソース読み込み、およびメインループ開始を行う。

        Returns:
            None
        """

        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 10
        self.sprite_y = 10

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """毎フレーム呼ばれる更新処理。

        十字キーの入力に応じてスプライト座標を1pxずつ更新し、
        画面外（0〜SCREEN_SIZE_W/H）へ出ないよう制限する。

        Returns:
            None
        """
        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            self.sprite_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < SCREEN_SIZE_W - self.sprite_w:
            self.sprite_x += 1
        if pyxel.btn(pyxel.KEY_UP) and self.sprite_y > 0:
            self.sprite_y -= 1
        if pyxel.btn(pyxel.KEY_DOWN) and self.sprite_y < SCREEN_SIZE_H - self.sprite_h:
            self.sprite_y += 1

    def draw(self) -> None:
        """毎フレーム呼ばれる描画処理。

        画面クリア後、タイルマップ0の領域 (0, 0, SCREEN_SIZE_W, SCREEN_SIZE_H) を
        画面座標 (0, 0) へ描画し（透明色インデックスは 0）、その上に
        イメージバンク0の (16, 0, sprite_w, sprite_h) からスプライトを描画する。

        Returns:
            None
        """
        pyxel.cls(0) # 画面クリア
        pyxel.bltm(
            0,  # x: 画面上の描画開始X座標（ピクセル単位）
            0,  # y: 画面上の描画開始Y座標（ピクセル単位）
            0,  # tm: 使用するタイルマップ番号（0〜）
            0,  # u: タイルマップ上の切り出し開始X座標（ピクセル単位）
            0,  # v: タイルマップ上の切り出し開始Y座標（ピクセル単位）
            SCREEN_SIZE_W,  # w: 切り出す幅（ピクセル単位）
            SCREEN_SIZE_H,  # h: 切り出す高さ（ピクセル単位）
            0,  # colkey: 透明色として扱うカラーパレット番号（0=黒を透過）
        )

        pyxel.blt(
            self.sprite_x,  # x: 現在の描画位置X
            self.sprite_y,  # y: 現在の描画位置Y
            0,  # img: 読み込むイメージバンク番号（0〜2）
            16,  # u: イメージバンク内の切り出し開始X座標
            0,  # v: イメージバンク内の切り出し開始Y座標
            self.sprite_w,  # w: 切り出す幅（正の値）
            self.sprite_h,  # h: 切り出す高さ（正の値）
        )


GameController()
