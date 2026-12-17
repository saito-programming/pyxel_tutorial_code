import pyxel


class GameController:
    """Pyxelを使ったゲームの初期化およびメインループを制御するコントローラークラス。

    Attributes:
        sprite_w (int): スプライトの描画・切り出し幅（ピクセル単位）。
        sprite_h (int): スプライトの描画・切り出し高さ（ピクセル単位）。
    """

    def __init__(self) -> None:
        """ゲームウィンドウの初期化、リソースの読み込み、メインループの開始を行う。"""
        self.sprite_w = 8
        self.sprite_h = 8

        pyxel.init(128, 128, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """毎フレーム呼ばれる更新処理。

        入力処理やキャラクター座標・ゲーム状態の更新などを記述する。
        """
        pass

    def draw(self) -> None:
        """毎フレーム呼ばれる描画処理。

        画面中央を基準にオフセットした位置へ、イメージバンク0の指定領域からスプライトを描画する。
        """
        pyxel.blt(
            (pyxel.width / 2) - self.sprite_w,  # x: 画面中央Xからスプライト幅分だけ左へずらした描画位置
            (pyxel.height / 2) - self.sprite_h,  # y: 画面中央Yからスプライト高さ分だけ上へずらした描画位置
            0,  # img: 読み込むイメージバンク番号（0〜2）
            16,  # u: イメージバンク内の切り出し開始X座標
            0,  # v: イメージバンク内の切り出し開始Y座標
            self.sprite_w,  # w: 切り出す幅（正の値）
            self.sprite_h,  # h: 切り出す高さ（正の値）
        )


GameController()
