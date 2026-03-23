from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>ByteForge Corp – Système en ligne</h1>'

@app.route('/status')
def status():
    return {'status': 'ok', 'version': '1.0'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)