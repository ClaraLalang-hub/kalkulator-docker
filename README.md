
# Kalkulator Sederhana dengan Docker

Aplikasi web kalkulator sederhana (tambah, kurang, kali, bagi) yang dibuat dengan Python Flask dan dijalankan di dalam Docker container.

* **Nama:** Clara La'lang
* **Kelas:** RPL (Komputasi Paralel dan Terdistribusi)
* **Kampus:** Universitas Widya Gama Mahakam Samarinda

## Tujuan
Memahami proses containerisasi aplikasi: membuat Dockerfile, membangun image, dan menjalankan aplikasi dalam container menggunakan Docker Desktop dan WSL 2.

## Teknologi
Python 3.12, Flask, Docker Desktop (WSL 2)

## Struktur Proyek

```text
kalkulator-docker/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
└── image/
```

## Penjelasan Dockerfile

| Instruksi | Fungsi |
|---|---|
| `FROM python:3.12-slim` | Memakai image dasar Python versi ringan |
| `WORKDIR /app` | Menentukan folder kerja di dalam container |
| `COPY requirements.txt .` | Menyalin daftar dependensi lebih dulu agar cache layer dimanfaatkan |
| `RUN pip install --no-cache-dir -r requirements.txt` | Memasang Flask saat build image |
| `COPY app.py .` | Menyalin kode aplikasi ke container |
| `EXPOSE 5000` | Menandai port yang dipakai aplikasi |
| `CMD ["python", "app.py"]` | Perintah yang dijalankan saat container start |

## Cara Menjalankan

```bash
docker build -t kalkulator-app .
docker run -d -p 5000:5000 --name kalkulator kalkulator-app
```

Buka aplikasi: http://localhost:5000

## Hasil Pengujian

| No | Input | Hasil yang Diharapkan | Hasil Aktual |
|---|---|---|---|
| 1 | 100 + 15 | 115.0 | 115.0 |
| 2 | 100 - 15 | 85.0 | 85.0 |
| 3 | 100 * 15 | 1500.0 | 1500.0 |
| 4 | 100 / 4 | 25.0 | 25.0 |
| 5 | 100 / 0 | Pesan error | Tidak bisa membagi dengan nol |


## Screenshot

### 1. Docker Container Berhasil Dijalankan

Container kalkulator berhasil dijalankan melalui Docker Desktop. Hal ini ditandai dengan indikator berwarna hijau dan port 5000:5000.

![Docker Container Running](image/Gambar1.jpeg)

**Gambar 1.** Tampilan Docker Desktop saat container kalkulator berjalan.

### 2. Aplikasi Kalkulator Berhasil Dibuka

Aplikasi kalkulator berhasil dijalankan melalui Docker dan dapat diakses menggunakan browser melalui alamat http://localhost:5000.

![Aplikasi Kalkulator](image/Gambar2.jpeg)

**Gambar 2.** Tampilan aplikasi kalkulator yang berhasil dijalankan.