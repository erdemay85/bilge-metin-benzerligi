print("BİLGE AI - Akıllı Ders Notu Analiz Sistemi")
print("Projemiz başlatılıyor...")
!pip install -q transformers sentence-transformers
!pip install -q pypdf gradio
from sentence_transformers import SentenceTransformer

print("BİLGE AI modelini hazırlıyoruz...")
model_adi = "BILGEM-AI/Bilge-embedding-1B"

print("Kullanılacak model:", model_adi)
from sentence_transformers import SentenceTransformer

model_adi = "BILGEM-AI/Bilge-embedding-1B"

model = SentenceTransformer(model_adi)

print("BİLGE modeli başarıyla yüklendi!")
!pip install -U sentence-transformers transformers
import torch
import sentence_transformers
import transformers

print("Kurulum kontrolü tamamlandı")
print("PyTorch:", torch.__version__)
print("Transformers:", transformers.__version__)
!pip install "huggingface-hub>=0.25.0,<2.0"
from sentence_transformers import SentenceTransformer

model_adi = "BILGEM-AI/Bilge-embedding-1B"

model = SentenceTransformer(model_adi)

print("Model başarıyla yüklendi!")
metinler = [
    "Yapay zeka nedir?",
    "Bilgisayar programcılığı nedir?",
    "Python programlama dili"
]

vektorler = model.encode(metinler)

print(vektorler.shape)
from sklearn.metrics.pairwise import cosine_similarity

benzerlik = cosine_similarity(vektorler)

print(benzerlik)
import numpy as np

for i in range(len(metinler)):
    for j in range(i+1, len(metinler)):
        print(metinler[i])
        print(metinler[j])
        print("Benzerlik:", benzerlik[i][j])
        print("----------------")
      import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(7,5))

sns.heatmap(
    benzerlik,
    annot=True,
    cmap="YlGnBu",
    xticklabels=metinler,
    yticklabels=metinler
)

plt.title("Metin Benzerlik Matrisi")
plt.show()
test_metinleri = [
    "Yapay zeka nedir?",
    "Makine öğrenmesi nedir?",
    "Bilgisayar programcılığı nedir?",
    "Python programlama dili nedir?",
    "Web tasarımı nasıl yapılır?",
    "Veritabanı nedir?",
    "Robotik kodlama nedir?",
    "İnternet güvenliği nedir?",
    "Yazılım geliştirme nedir?",
    "Bilgisayar donanımı nedir?"
]

test_vektorleri = model.encode(test_metinleri)

test_benzerlik = cosine_similarity(test_vektorleri)

print("10 TEST BAŞARIYLA TAMAMLANDI")

for i in range(10):
    print(i+1, test_metinleri[i])
for i in range(10):
    for j in range(i+1, 10):
        print(test_metinleri[i], "-", test_metinleri[j])
        print("Benzerlik:", round(test_benzerlik[i][j], 3))
        print("----------------------")
