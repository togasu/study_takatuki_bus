# ...existing code...
import time
import secrets

# delayはバスの遅延などを考慮して、出発時刻の+5分以内までは待機します。

# dbに関しては定義するか、どこからかインポートしてください

def get_id(delay):
    """
    NFCリーダーを使用してIDmを取得する関数を疑似的に再現したもの。
    ランダムで1人選び、20%で idm_univ、80%で idm_bus を返す。
    """
    try:
        # ユーザー数を取得
        total = db.Session.query(db.User).count()
        if total == 0:
            return None

        # ランダムなオフセットを決定して1件取得
        idx = secrets.randbelow(total)
        user = db.Session.query(db.User).offset(idx).limit(1).one_or_none()
        if user is None:
            return None

        # 20% の確率で idm_univ、それ以外は idm_bus
        if secrets.randbelow(100) < 20:
            idm = user.idm_univ
        else:
            idm = user.idm_bus

        return idm
    except Exception as e:
        print("ID生成エラー:", e)
        return None