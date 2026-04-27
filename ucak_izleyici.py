import redis
import json

r = redis.Redis(host='localhost', port=6379, db=0)
p = r.pubsub()
p.subscribe('ucuslar')

print("CANLI RADAR: Türkiye üzerindeki uçuşlar izleniyor...\n")

for message in p.listen():
    if message['type'] == 'message':
        # Gelen JSON paketini Python sözlüğüne çevir
        ucak = json.loads(message['data'].decode('utf-8'))
        
        print(f"--- YENİ SİNYAL ---")
        print(f"Uçak: {ucak['kod']}")
        print(f"Konum: {ucak['enlem']}, {ucak['boylam']}")
        print(f"Hız: {ucak['hiz']} m/s")
        print("-" * 20)