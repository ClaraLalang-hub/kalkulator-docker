
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,100:2C5364&height=200&section=header&text=KALKULATOR%20DOCKER&fontSize=40&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Aplikasi%20Kalkulator%20Berbasis%20Web&descAlignY=60&descSize=18" width="100%" alt="Kalkulator Docker">

### Aplikasi Kalkulator Berbasis Web

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

---

## 📌Kalkulator Sederhana dengan Docker

Aplikasi web kalkulator sederhana (tambah, kurang, kali, bagi) yang dibuat dengan Python Flask dan dijalankan di dalam Docker container.

* **Nama:** Clara La'lang
* **Kelas:** RPL (Komputasi Paralel dan Terdistribusi)
* **Kampus:** Universitas Widya Gama Mahakam Samarinda

## Tujuan
Memahami proses containerisasi aplikasi: membuat Dockerfile, membangun image, dan menjalankan aplikasi dalam container menggunakan Docker Desktop dan WSL 2.

## 🛠️ Teknologi yang Digunakan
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

## Screenshot

### 1. Docker Container Berhasil Dijalankan

Container kalkulator berhasil dijalankan melalui Docker Desktop. Hal ini ditandai dengan indikator berwarna hijau dan port 5000:5000.

![Docker Container Running](image/Gambar1.jpeg)

**Gambar 1.** Tampilan Docker Desktop saat container kalkulator berjalan.

### 2. Aplikasi Kalkulator Berhasil Dibuka

Aplikasi kalkulator berhasil dijalankan melalui Docker dan dapat diakses menggunakan browser melalui alamat http://localhost:5000.

![Aplikasi Kalkulator](image/Gambar2.jpeg)

**Gambar 2.** Tampilan aplikasi kalkulator yang berhasil dijalankan.


### 3. Pengujian Aplikasi

#### a. Pengujian Penjumlahan

Pengujian operasi penjumlahan menggunakan angka 100 dan 15.

![Pengujian Penjumlahan](image/Gambar3.jpeg)

**Gambar 3.** Hasil pengujian penjumlahan.

#### b. Pengujian Pengurangan

Pengujian operasi pengurangan menggunakan angka 100 dan 15.

![Pengujian Pengurangan](image/Gambar4.jpeg)

**Gambar 4.** Hasil pengujian pengurangan.

#### c. Pengujian Perkalian

Pengujian operasi perkalian menggunakan angka 100 dan 15.

![Pengujian Perkalian](image/Gambar5.jpeg)

**Gambar 5.** Hasil pengujian perkalian.

#### d. Pengujian Pembagian

Pengujian operasi pembagian menggunakan angka 100 dan 4.

![Pengujian Pembagian](image/Gambar6.jpeg)

### e.Pengujian Pembagian dengan nol

Pengujian operasi pembagian dengan memasukkan angka 100 dan 0 pada operasi pembagian.Aplikasi menampilkan pesan kesalahan karena pembagian dengan nol tidak diperbolehkan.

![Pengujian Pembagian](image/Gambar7.jpeg)
**Gambar 6.** Hasil pengujian pembagian.

### 4. Hasil Pengujian

## 🧪 Hasil Pengujian

| No | Input | Hasil yang Diharapkan | Hasil Aktual |
|---|---|---|---|
| 1 | 100 + 15 | 115.0 | 115.0 |
| 2 | 100 - 15 | 85.0 | 85.0 |
| 3 | 100 * 15 | 1500.0 | 1500.0 |
| 4 | 100 / 4 | 25.0 | 25.0 |

## 💡 Pembahasan

Berdasarkan proses pembuatan dan pengujian, aplikasi kalkulator berbasis web berhasil dibuat menggunakan bahasa pemrograman Python dengan framework Flask. Aplikasi ini memiliki empat operasi dasar matematika, yaitu penjumlahan, pengurangan, perkalian, dan pembagian.

Docker digunakan untuk menjalankan aplikasi di dalam container. Dengan menggunakan Docker, aplikasi beserta kebutuhan dependensinya dapat dikemas sehingga lebih mudah dijalankan tanpa harus melakukan pengaturan lingkungan Python secara manual pada komputer lain.

Berdasarkan hasil pengujian, seluruh operasi perhitungan berhasil menghasilkan nilai sesuai dengan yang diharapkan. Pengujian juga dilakukan terhadap pembagian dengan nol. Pada kondisi tersebut, aplikasi menampilkan pesan kesalahan "Tidak bisa membagi dengan nol" sehingga aplikasi dapat menangani input yang tidak valid dengan baik.

Dengan demikian, penggunaan Docker membantu proses menjalankan dan mengemas aplikasi agar lebih konsisten, sedangkan Flask digunakan untuk membangun aplikasi kalkulator berbasis web.

## ⚙️ Kendala dan Solusi

Selama proses pembuatan dan pengujian aplikasi kalkulator berbasis web menggunakan Docker, terdapat beberapa kendala yang ditemukan. Berikut adalah kendala dan solusi yang dilakukan:

| No. | Kendala | Solusi |
|---|---|---|
| 1 | Docker Desktop belum aktif sehingga aplikasi tidak dapat dijalankan menggunakan Docker. | Membuka Docker Desktop dan memastikan Docker sudah berjalan. |
| 2 | Aplikasi tidak dapat diakses melalui browser. | Memeriksa status container dan memastikan port 5000 sudah terhubung dengan benar. |
| 3 | Terjadi kesalahan ketika melakukan operasi pembagian dengan nol. | Menambahkan penanganan kesalahan agar aplikasi menampilkan pesan bahwa pembagian dengan nol tidak diperbolehkan. |
| 4 | Aplikasi membutuhkan pengaturan lingkungan agar dapat dijalankan pada komputer lain. | Menggunakan Docker untuk mengemas aplikasi beserta dependensinya ke dalam container. |

## 📚 Referensi

1. Docker Inc. (n.d.). *Docker Documentation*. https://docs.docker.com/
2. Pallets Projects. (n.d.). *Flask Documentation*. https://flask.palletsprojects.com/
3. Python Software Foundation. (n.d.). *Python Documentation*. https://docs.python.org/3/
