# E-Commerce Public Dataset Dashboard

## Cara Menjalankan Dashboard

Pastikan sudah berada di folder utama project, yaitu folder `submission`.

Struktur folder yang digunakan adalah sebagai berikut.

```text
submission
├── dashboard
│   ├── dashboard.py
│   ├── main_data.csv
│   └── rfm_data.csv
├── data
├── notebook.ipynb
├── README.md
└── requirements.txt
```

Install seluruh library yang dibutuhkan dengan menjalankan perintah berikut di terminal.

```bash
pip install -r requirements.txt
```

Jalankan dashboard Streamlit dengan perintah berikut.

```bash
streamlit run dashboard/dashboard.py
```

Jika menggunakan Mac dan perintah `streamlit` tidak terbaca, gunakan perintah berikut.

```bash
python3 -m streamlit run dashboard/dashboard.py
```

Setelah perintah dijalankan, dashboard akan terbuka secara otomatis di browser.

Jika dashboard tidak terbuka otomatis, buka alamat berikut secara manual di browser.

```text
http://localhost:8501
```

Untuk menghentikan dashboard, kembali ke terminal lalu tekan `Control + C`.