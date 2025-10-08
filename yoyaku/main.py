
from flask import Flask, render_template

app = Flask(__name__, static_folder='static', template_folder='templates')


@app.route('/')
def index():
	# Render the provided templates/top.html
	return render_template('top.html')


# Expose WSGI application object for mod_wsgi-express
application = app


if __name__ == '__main__':
	# Run a debug server for local development
	app.run(host='0.0.0.0', port=8000, debug=True)
