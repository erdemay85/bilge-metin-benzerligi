import os
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükle
load_dotenv()

MODEL_NAME = "BILGEM-AI/Bilge-embedding-1B"
HF_TOKEN = os.getenv("HF_TOKEN", "")
HEATMAP_PATH = os.path.join("assets", "heatmap_ornek.png")

ORNEK_METINLER = [
    "Makine öğrenmesi ve yapay zeka hızla gelişiyor.",
    "Derin öğrenme modelleri büyük veri setleriyle eğitilir.",
    "Bugün hava çok güneşli ve sıcak.",
    "Yarın yağmur yağması bekleniyor, şemsiyeni al.",
    "Python, veri bilimi için en popüler programlama dilidir.",
    "Kod yazarken temiz ve okunaklı yapı kurmak önemlidir.",
]
