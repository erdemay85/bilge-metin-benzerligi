def modeli_yukle():    
 if HF_TOKEN and HF_TOKEN != "hf_KENDI_TOKENINIZ_BURAYA":    
login(token=HF_TOKEN) 
 model = SentenceTransformer(MODEL_NAME, trust_remote_code=True)
  return model
def benzerlik_hesapla(model, metinler):
 vektorler = model.encode(metinler, normalize_embeddings=True)
      return cosine_similarity(vektorler)
def isi_haritasi_kaydet(benzerlik_matrisi, metin_sayisi, cikti_yolu=HEATMAP_PATH):
     os.makedirs(os.path.dirname(cikti_yolu), exist_ok=True)
     plt.figure(figsize=(8, 6), dpi=150)
     sns.heatmap(benzerlik_matrisi, annot=True, fmt=".2f", cmap="viridis",
                   vmin=0, vmax=1, cbar_kws={"label": "Kosinüs Benzerliği"})
     plt.title("Metin Benzerlik Matrisi (Bilge-embedding-1B)")
    plt.tight_layout()
 plt.savefig(cikti_yolu, bbox_inches="tight", dpi=150)
 plt.close()
