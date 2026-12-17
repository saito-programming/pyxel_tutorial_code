import pyxel


class GameController:
    """Pyxelを使ったゲームの初期化およびメインループを制御するコントローラークラス。

    Attributes:
        sprite_w (int): スプライトの描画・切り出し幅（ピクセル単位）。
        sprite_h (int): スプライトの描画・切り出し高さ（ピクセル単位）。
        sprite_x (int): スプライトの現在のX座標。
        sprite_y (int): スプライトの現在のY座標。
        screen_w (int): ゲーム画面の幅（ピクセル単位）。
        screen_h (int): ゲーム画面の高さ（ピクセル単位）。
    """

    def __init__(self) -> None:
        """スプライトや画面サイズの初期設定を行い、Pyxelの初期化・リソース読み込み・メインループ開始を実行する。

        Raises:
            pyxel.PyxelError: リソースファイル（``main.pyxres``）の読み込みに失敗した場合など。
        """
        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 28
        self.sprite_y = 20

        self.screen_w = 64
        self.screen_h = 48

        pyxel.init(self.screen_w, self.screen_h, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """毎フレーム呼ばれる更新処理。

        左右キーの押下状態に応じて、画面内に収まる範囲でスプライトのX座標を
        1ピクセルずつ左右に移動させる。
        """
        if pyxel.btn(pyxel.KEY_LEFT) and self.sprite_x > 0:
            self.sprite_x -= 1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.sprite_x < self.screen_w - self.sprite_w:
            self.sprite_x += 1

    def draw(self) -> None:
        """毎フレーム呼ばれる描画処理。

        イメージバンク0の座標 ``(16, 0)`` から幅・高さ分のスプライトを切り出し、
        現在の ``(sprite_x, sprite_y)`` 位置へ描画する。
        """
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
