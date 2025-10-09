from flask import Flask, render_template

app = Flask(__name__, static_folder='static', template_folder='templates')


@app.route('/')
def index():
	# top.htmlを表示
	return render_template('top.html')


# wsgi.pyからFlaskアプリケーションをインポートできるようにする
application = app


if __name__ == '__main__':
	# ローカルでのデバッグ実行用
	app.run(host='0.0.0.0', port=8000, debug=True)
