import pyxel

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = 8 * 8 * 2
SCREEN_SIZE_H = 8 * 8 * 2


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。"""

    def __init__(self) -> None:
        """Pyxelの初期化、リソース読み込み、およびメインループ開始を行う。"""
        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """毎フレーム呼ばれる更新処理。"""
        pass

    def draw(self) -> None:
        """毎フレーム呼ばれる描画処理。

        タイルマップ0の領域 (0, 0, SCREEN_SIZE_W, SCREEN_SIZE_H) を
        画面座標 (0, 0) へ描画する（透明色インデックスは 0）。
        """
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


GameController()
