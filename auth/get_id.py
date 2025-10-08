import time
import secrets

# delayはバスの遅延などを考慮して、出発時刻の+5分以内までは待機します。

def get_id(delay):
    """
    NFCリーダーを使用してIDmを取得する関数を疑似的に再現したもの。
    """
    try:
        # 実機読み取りの待ち時間を簡易にシミュレート（最大2秒）
        time.sleep(min(delay, 2))
        # 8バイト分のランダムな16進表現（例: 'A1B2C3D4E5F60708'）
        idm = secrets.token_hex(8).upper()
        return idm
    except Exception as e:
        print("ID生成エラー:", e)
        return None