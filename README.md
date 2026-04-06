# Proyek Pertama: Menyelesaikan Permasalahan HR Jaya Jaya Maju

## Business Understanding

Perusahaan Jaya Jaya Maju menghadapi tingkat attrition (keluar masuk karyawan) yang tinggi mencapai 10%, yang berdampak pada meningkatnya biaya rekrutmen, pelatihan, dan menurunnya produktivitas tim. Departemen Human Resources (HR) membutuhkan alat analisis dan dashboard untuk memahami faktor-faktor utama yang menyebabkan karyawan resign sehingga dapat mengambil langkah pencegahan yang tepat.

### Permasalahan Bisnis

Beberapa permasalahan utama yang dihadapi perusahaan:

1. Faktor apa saja yang paling signifikan mempengaruhi keputusan karyawan untuk keluar (resign) dari perusahaan?
2. Bagaimana cara memprediksi karyawan yang berpotensi untuk keluar di masa depan berdasarkan data historis?
3. Bagaimana cara memonitor metrik *attrition* dan faktor-faktor penyebabnya secara interaktif melalui dashboard?

### Cakupan Proyek

Cakupan proyek ini meliputi:

1. **Data Wrangling & Exploratory Data Analysis (EDA)**: Membersihkan data, menangani *missing values*, dan menganalisis korelasi visual antara metrik karyawan (seperti OverTime, JobRole, MonthlyIncome) terhadap tingkat *attrition*.
2. **Data Preprocessing**: Melakukan *Label Encoding* pada fitur kategorikal dan menangani ketidakseimbangan data (*imbalanced data*) menggunakan teknik SMOTE (Synthetic Minority Over-sampling Technique).
3. **Machine Learning Modeling**: Membangun, melatih, dan mengevaluasi model prediksi menggunakan algoritma Random Forest dan XGBoost.
4. **Deployment**: Menyimpan model *machine learning* terbaik ke dalam file `.pkl` agar siap digunakan.
5. **Pembuatan Business Dashboard**: Menggunakan Looker Studio untuk memantau metrik HR secara *real-time*.

### Persiapan

Sumber data: Dataset HR Employee Attrition

Setup environment:
```
#Aktifkan virtual environment di terminal
conda create --name attrition-analysis python=3.9
#Aktifkan virtual environment
conda activate attrition-analysis
#Instal semua library yang dibutuhkan
pip install -r requirements.txt
```

## Business Dashboard

Dashboard dibuat menggunakan Looker Studio untuk membantu HR memonitor kondisi karyawan secara interaktif. Dashboard menampilkan beberapa visualisasi utama:

1. Attrition berdasarkan *job role*
2. Attrition berdasarkan *overtime*
3. Attrition berdasarkan departemen
4. Attrition berdasarkan umur
5. Attrition berdasarkan *gender*

Link Dashboard: https://lookerstudio.google.com/reporting/70470897-a556-453d-be16-ba8c148cbc1f

## Conclusion

Berdasarkan analisis data yang telah dibuat, ditemukan beberapa faktor utama yang mempengaruhi tingginya attrition:

1. Karyawan yang sering lembur memiliki kemungkinan resign lebih tinggi.
2. Departemen Sales memiliki tingkat attrition tertinggi dibanding departemen lain.
3. Karyawan dengan umur 30-40 tahun cenderung memiliki tingkat attrition lebih tinggi.
4. Karyawan dengan gender laki-laki cenderung memiliki tingkat attrition lebih tinggi.

Sebagai solusi prediktif, model XGBoost Classifier berhasil dikembangkan dan dievaluasi dengan akurasi yang memadai untuk memprediksi potensi attrition. Model ini telah diekspor menjadi model_hr_attrition.pkl.

### Rekomendasi Action Items (Optional)

Berdasarkan hasil analisis, perusahaan disarankan untuk:

1. Mengurangi beban kerja lembur yang berlebihan.
2. Meningkatkan program onboarding dan engagement untuk karyawan baru.
3. Melakukan evaluasi struktur gaji terutama pada departemen dengan attrition tinggi.
4. Mengembangkan program retensi berbasis data untuk karyawan dengan risiko resign tinggi.