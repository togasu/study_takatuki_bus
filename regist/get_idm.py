import secrets

def get_idm():
    """
    学生証のIDmを生成
    """
    try:
        # 8バイト分のランダムな16進表現（例: 'A1B2C3D4E5F60708'）
        idm = secrets.token_hex(8).upper()
        return idm
    except Exception as e:
        print("ID生成エラー:", e)
        return None
