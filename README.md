# UAS Pengolahan Citra Digital - Klasifikasi Penyakit Daun Bayam
Nama: Wahyu_Adhi_antomo
NIM : 241011400776

Model : EfficientNet-B0 pretrained ImageNet (PyTorch), 100 epoch
Kelas : anthracnose, bacterial_spot, downy_mildew, healthy, pest_damage
Bobot : best.pt

## Isi folder
- best.pt            : bobot terbaik hasil training
- app.py             : aplikasi (Gradio) yang memakai best.pt
- requirements.txt   : daftar library
- hasil/             : log training, grafik, classification report, confusion matrix (validation & test)
- contoh_gambar/     : contoh gambar uji
- notebook .ipynb    : kode training (jika tersalin)

## Menjalankan aplikasi
pip install -r requirements.txt
python app.py
Buka alamat lokal yang muncul (http://127.0.0.1:7860), lalu unggah foto daun bayam.
