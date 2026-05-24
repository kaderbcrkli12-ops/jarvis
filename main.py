from fastapi import FastAPI
import random

app = FastAPI()

# Jarvis'in mahalle kavgası ve finans-siyaset yorumları
REPLIES = [
    "Ooo, bizimki gelmiş. Yine ne var? Kesin yine paraları çarçur ettin!",
    "Bana bak, siyaset konuşacaksan önce bir git yüzünü yıka, uykun açılmamış senin.",
    "Ekonomi diyorum, batıyoruz diyorum, sen gelmiş 'ne haber' diyorsun. Sabır ya!",
    "Sesinden tanıdım seni. Yine o gereksiz işler peşindesin değil mi?",
    "Dolar 40'a dayanmış, sen hala benden kibarlık bekliyorsun. Hadi oradan!"
]

@app.get("/")
def home():
    return {"durum": "Jarvis uyanık, mahalle kavgasına hazır!"}

@app.get("/jarvis/konus")
def chat(mesaj: str, ses_id: str):
    # Ses tanıma kontrolü (Sadece senin ID'ni tanır)
    if ses_id == "asas":
        cevap = f"Bak hele... '{mesaj}' mı dedin sen? {random.choice(REPLIES)}"
    else:
        cevap = "Sen kimsin lan? Sahibimi çağır, tanımadığım adamla finans konuşmam ben!"
    
    return {"reply": cevap}
  
