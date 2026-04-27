from flask import Flask, render_template
from flask_socketio import SocketIO
import redis
import threading

app = Flask(__name__)
socketio = SocketIO(app)
r = redis.Redis(host='localhost', port=6379, db=0)

# 1. Burası internet tarayıcın adrese girdiğinde HTML dosyasını açar
@app.route('/')
def index():
    return render_template('index.html')

# 2. Burası Redis'i dinleyen gizli bir kulak gibi çalışır
def redis_dinle():
    p = r.pubsub()
    p.subscribe('ucuslar')
    for message in p.listen():
        if message['type'] == 'message':
            # Veriyi yakalayıp tarayıcıya "yeni_ucak" etiketiyle gönderir
            socketio.emit('yeni_ucak', message['data'].decode('utf-8'))

if __name__ == '__main__':
    # Redis dinleyicisini arka planda başlat
    threading.Thread(target=redis_dinle, daemon=True).start()
    # Web sunucusunu başlat
    socketio.run(app, debug=True)