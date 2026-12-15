# Mini Drive UMKM Tasikmalaya

Proyek mini object storage menggunakan Python dan `boto3`. Demo Colab memakai `moto.mock_aws()` sebagai simulasi layanan S3, sedangkan `src/mini_drive.py` dapat diarahkan ke endpoint S3-compatible sungguhan.

## Fitur
1. Membuat bucket `umkm-tasik`.
2. Mengunggah lima foto produk ke prefix `produk/`.
3. Menampilkan daftar objek berdasarkan prefix `produk/`.
4. Membuat presigned URL GET dengan masa berlaku 600 detik (10 menit).

## Struktur
```text
.
├── src/
│   └── mini_drive.py
├── docs/
│   ├── NASKAH_VIDEO_DEMO.md
│   └── PANDUAN_GITHUB.md
├── colab_moto_demo.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## A. Demo simulasi di Google Colab
1. Buka Google Colab dan buat notebook baru.
2. Salin/unggah `colab_moto_demo.ipynb`.
3. Jalankan sel secara berurutan.
4. Saat diminta, unggah lima foto produk berformat JPG/JPEG/PNG.
5. Pastikan output menampilkan bucket dibuat, lima `UPLOAD OK`, daftar lima objek, dan presigned URL dengan `ExpiresIn=600`.

**Catatan:** `moto.mock_aws()` adalah simulasi lokal di memori. Presigned URL dari simulasi ini bukan tautan publik dan tidak membuktikan akses melalui browser ke server S3 sungguhan.

## B. Menjalankan terhadap endpoint S3-compatible
Contoh ini memerlukan layanan S3-compatible yang sudah berjalan dan kredensial yang sah. Jangan commit kredensial ke GitHub.

```bash
python -m pip install -r requirements.txt
```

Atur variabel lingkungan sesuai layanan yang digunakan:
- `S3_ENDPOINT_URL`
- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `AWS_DEFAULT_REGION` (opsional, default `us-east-1`)

Letakkan lima foto dalam folder `sample_photos/`, lalu jalankan:
```bash
python src/mini_drive.py
```

## Keamanan
- Jangan menyimpan access key/secret key di source code atau repository.
- Presigned URL bersifat bearer URL: siapa pun yang memilikinya dapat mengakses objek selama URL masih berlaku.
- URL 10 menit dibuat dengan `ExpiresIn=600`.

## Pengungkapan penggunaan AI
Gunakan pernyataan ini hanya jika sesuai dengan proses pengerjaan sebenarnya:
> AI digunakan sebagai alat bantu untuk menyusun kerangka dokumentasi dan memeriksa contoh kode. Seluruh kode dan hasil eksekusi diperiksa kembali oleh penyusun. Demo pada Google Colab menggunakan Moto sebagai simulasi S3.
