import redis
import time
import json
import random

r = redis.Redis(host='localhost', port=6379, db=0)

# Örnek uçaklarımız
ucaklar = [
    {"kod": "THY1923", "enlem": 39.93, "boylam": 32.85},
    {"kod": "PGT2024", "enlem": 41.00, "boylam": 28.97},
    {"kod": "DLM4455", "enlem": 36.88, "boylam": 30.70},
    {"kod": "IZM3535", "enlem": 38.42, "boylam": 27.14}
]

print("Simülasyon Modu: Uçaklar hareket ettiriliyor...")

while True:
    try:
        for ucak in ucaklar:
            # Uçakları rastgele küçük miktarlarda hareket ettirelim
            ucak["enlem"] += random.uniform(-0.01, 0.01)
            ucak["boylam"] += random.uniform(-0.01, 0.01)
            ucak["hiz"] = random.randint(200, 300)

            # Redis'e gönder
            r.publish('ucuslar', json.dumps(ucak))
            print(f"Yayınlandı: {ucak['kod']} -> {round(ucak['enlem'], 2)}, {round(ucak['boylam'], 2)}")
        
        # 2 saniyede bir güncelle (Çok daha akıcı!)
        time.sleep(2)

    except Exception as e:
        print(f"Hata: {e}")
        break