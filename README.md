# Kalkulator Geometri Visual

Aplikasi alat bantu interaktif berbasis Python & Streamlit untuk memvisualisasikan dan menghitung properti geometri bangun datar (2D) dan bangun ruang (3D).

## Fitur Utama

1.  **Luas & Keliling (2D)**

    - Menghitung luas dan keliling berbagai bangun datar (Persegi, Lingkaran, Segitiga, Trapesium, dll).
    - Visualisasi gambar 2D statis menggunakan `Matplotlib`.

2.  **Volume & Luas Permukaan (3D)**

    - Menghitung volume dan luas permukaan bangun ruang (Kubus, Balok, Bola, Tabung, Kerucut, Limas).
    - **Visualisasi 3D Interaktif** menggunakan `Plotly` (bisa diputar dan diperbesar).

3.  **Komparasi Bangun Ruang**

    - Membandingkan dua bangun ruang berbeda secara berdampingan.
    - Analisis selisih volume dan luas permukaan secara otomatis.

4.  **Pythagoras & Trigonometri**

    - Kalkulator sisi segitiga siku-siku (Teorema Pythagoras).
    - Kalkulator dan visualisasi nilai Trigonometri (Sin, Cos, Tan) dan inversnya.

5.  **Jaring-Jaring Bangun Ruang**

    - Visualisasi edukatif bagaimana bangun ruang "dibuka" menjadi pola datar (2D Net).

6.  **Riwayat Perhitungan**
    - Menyimpan history perhitungan sementara selama sesi aktif untuk referensi mudah.

## Teknologi yang Digunakan

- **Python 3.13.7**
- **[Streamlit](https://streamlit.io/)** - Framework utama untuk UI web.
- **Matplotlib** - Untuk plotting grafik 2D.
- **Plotly** - Untuk plotting grafik 3D interaktif.
- **Numpy** - Untuk komputasi numerik array dan koordinat geometri.

## Cara Menjalankan (Local)

1.  **Clone repository ini:**

    ```bash
    git clone https://github.com/ZackBrawn/kalkulator.git
    cd kalkulator
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Jalankan aplikasi:**
    ```bash
    streamlit run kalkulator.py
    ```
    ```bash
    python -m streamlit run kalkulator.py
    ```

## Preview

Aplikasi ini menampilkan visualisasi dinamis yang berubah sesuai input angka yang Anda masukkan, memudahkan pemahaman tentang hubungan dimensi dengan bentuk geometri.

---

**Catatan:** Pastikan Anda memiliki koneksi internet saat pertama kali menjalankan untuk mengunduh library yang dibutuhkan.
