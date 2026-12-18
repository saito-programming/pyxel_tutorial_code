import pyxel

# 1タイル8px × 8タイル × 2 = 128px（タイルマップエディタの基準サイズに合わせた画面寸法）
SCREEN_SIZE_W = 8 * 8 * 2
SCREEN_SIZE_H = int(SCREEN_SIZE_W / 4 * 3)

WORLD_SIZE_W = 8 * 8 * 3
WORLD_SIZE_H = 8 * 8 * 3


class GameController:
    """Pyxelを用いたゲームの初期化、リソース読み込み、およびメインループを制御するコントローラークラス。

    スプライトの移動に合わせてタイルマップの切り出し位置（カメラ）を追従させ、
    ワールド境界を超えないようにスクロールを制御する。

    Attributes:
        sprite_w: 操作対象スプライトの幅（ピクセル単位）。
        sprite_h: 操作対象スプライトの高さ（ピクセル単位）。
        sprite_x: ワールド座標系におけるスプライトの現在X座標（左上が原点）。
        sprite_y: ワールド座標系におけるスプライトの現在Y座標（左上が原点）。
        camera_x: タイルマップ切り出し開始X座標（ワールド座標系、左上が原点）。
        camera_y: タイルマップ切り出し開始Y座標（ワールド座標系、左上が原点）。
    """

    def __init__(self) -> None:
        """Pyxelの初期化、リソース読み込み、およびメインループ開始を行う。

        `main.pyxres` を読み込んだ後、`pyxel.run()` で更新・描画ループへ遷移する。

        Returns:
            None
        """

        self.sprite_w = 8
        self.sprite_h = 8
        self.sprite_x = 10
        self.sprite_y = 10
        self.camera_x = 0
        self.camera_y = 0

        pyxel.init(SCREEN_SIZE_W, SCREEN_SIZE_H, title="Hello Pyxel")
        pyxel.load("main.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self) -> None:
        """毎フレーム呼ばれる更新処理。

        十字キーの入力に応じてワールド座標系でのスプライト位置を1pxずつ更新し、
        ワールド範囲（0〜WORLD_SIZE_W/H）内に制限する。その後、スプライト中心が
        画面中央に来るよう目標カメラ座標を算出し、ワールド端でクランプする。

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

        # スプライト中心を画面中央に合わせる
        target_camera_x = self.sprite_x + self.sprite_w // 2 - SCREEN_SIZE_W // 2
        target_camera_y = self.sprite_y + self.sprite_h // 2 - SCREEN_SIZE_H // 2

        # ワールド端でスクロールがはみ出さないよう制限
        max_camera_x = max(0, WORLD_SIZE_W - SCREEN_SIZE_W)
        max_camera_y = max(0, WORLD_SIZE_H - SCREEN_SIZE_H)
        self.camera_x = max(0, min(target_camera_x, max_camera_x))
        self.camera_y = max(0, min(target_camera_y, max_camera_y))

    def draw(self) -> None:
        """毎フレーム呼ばれる描画処理。

        画面クリア後、カメラ位置 `(camera_x, camera_y)` を基準にタイルマップ0から
        画面サイズ分を切り出して描画し（カラー0を透過）、その上にカメラ相対座標
        `(sprite_x - camera_x, sprite_y - camera_y)` へイメージバンク0の
        `(16, 0, sprite_w, sprite_h)` を描画する（カラー0を透過）。

        Returns:
            None
        """
        pyxel.cls(0)  # 画面クリア
        pyxel.bltm(
            0,  # x: 画面上の描画開始X座標（ピクセル単位、左上が原点）
            0,  # y: 画面上の描画開始Y座標（ピクセル単位、左上が原点）
            0,  # tm: 使用するタイルマップ番号（0〜）
            self.camera_x,  # u: タイルマップ上の切り出し開始X座標（ワールド座標系・ピクセル単位）
            self.camera_y,  # v: タイルマップ上の切り出し開始Y座標（ワールド座標系・ピクセル単位）
            SCREEN_SIZE_W,  # w: タイルマップから切り出す幅（ピクセル単位）
            SCREEN_SIZE_H,  # h: タイルマップから切り出す高さ（ピクセル単位）
            0,  # colkey: 透明色として扱うカラーパレット番号（0=黒を透過）
        )

        pyxel.blt(
            self.sprite_x
            - self.camera_x,  # x: 画面上の描画X座標（ワールド座標をカメラ基準へ変換）
            self.sprite_y
            - self.camera_y,  # y: 画面上の描画Y座標（ワールド座標をカメラ基準へ変換）
            0,  # img: 読み込むイメージバンク番号（0〜2）
            16,  # u: イメージバンク内の切り出し開始X座標（ピクセル単位）
            0,  # v: イメージバンク内の切り出し開始Y座標（ピクセル単位）
            self.sprite_w,  # w: 切り出す幅（ピクセル単位。負の値で左右反転）
            self.sprite_h,  # h: 切り出す高さ（ピクセル単位。負の値で上下反転）
            0,  # colkey: 透明色として扱うカラーパレット番号（0=黒を透過）
        )


GameController()
