# 最終応用課題
これをできれば講習はすべてショートカットできます。  
なお、それ相応の難しさにしております。  

## 仕様
- バスの乗車時にカードをタッチしたときに判定する機能
    - reservationのapprovedを乗車済みにする機能
- Userの登録とUserの削除機能
    - Userテーブルを作成すること
    - Userを指定して削除すること
- 予約する機能
    - パーソナル画面では次と次以降のバス, 現在予約しているバスを表示すること
    - 座席予約をできること
    - 座席キャンセルができること
    - エラーハンドリングがあること
    - ペナルティがかかった場合は予約ができないようにすること

### モデルの定義
モデルは定義は下記のように設定してください。  
マイグレーションの方法は各自にお任せします。  
```
class Bus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    busid = db.Column(db.Integer, nullable=False) # 何号車か
    departure_time = db.Column(db.DateTime, nullable=False)　# 出発時刻
    seats = db.Column(db.Integer,nullable=False) # 座席数
    ud = db.Column(db.Integer,nullable=False)  # 上りなら0、下りなら1
    bookable_time = db.Column(db.Integer,nullable=False) #デフォルト0,予約可能時間に合わせて変更
    status = db.Column(db.Integer,nullable=False)

class Seat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.Integer, nullable=False) # バス車内の座席番号
    bus_id = db.Column(db.Integer, nullable=False) # Bus.id
    reservations = db.relationship('Reservation', backref='seat', lazy=True)

class Reservation(db.Model):
    __tablename__ = 'reservation' #テーブル名を指定
    id = db.Column(db.Integer, primary_key=True)
    seat_number = db.Column(db.Integer, db.ForeignKey('seat.number'), nullable=False) # 座席番号
    bus_id = db.Column(db.Integer, db.ForeignKey('bus.id'), nullable=False) # Bus.id
    user_id = db.Column(db.Integer, nullable=False) # User.id
    approved = db.Column(db.Integer,nullable=False) # 0なら未乗車、1なら認証済み
    reserved_time = db.Column(db.DateTime) # 予約日時

class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False)
    idm_univ = db.Column(db.String(20), nullable=False)
    idm_bus = db.Column(db.String(20), nullable=False)
    regist_now_time = db.Column(db.DateTime,nullable=False) #登録された日時

class User_Penalty(db.Model):
    __tablename__ = "user_penalty"
    id = db.Column(db.Integer,primary_key=True)
    student_id = db.Column(db.Integer,nullable=False)
    penalty_count = db.Column(db.Integer)
    penalty_time = db.Column(db.DateTime)
```

### templatesやstaticの扱い
templatesのhtmlにあるstaticにあるcssなどは、実際に現在運用されているものから引き抜いています。
自分に都合の悪い部分は書き換えてもらって大丈夫です。

## 使い方
これはDockerという仮想環境上で動作させています。  
Docker Desktopがインストールされていないと動きませんので、下記の方法に従ってインストールしてください。  

- [Windowsの方法](https://qiita.com/zembutsu/items/a98f6f25ef47c04893b3)
- [Macの方法](https://hanlabo.co.jp/memorandum/3454/)


### 起動
最初の起動はこのようにしてください。
```
docker-compose up build -d
```

### 停止
Dockerでは停止すると
```
docker-compose down
```



### それぞれの実機環境に入る場合
```
docker exec -it コンテナ名 bash
```

なお。