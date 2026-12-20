
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
	return "<h1>Привет из контейнера! Статус: Энергетический щит активен</h1>

if __name__ == '__main__':
        app.run(host='0.0.0.0', port=500)
