# Kode Proyek — Segmentasi Permintaan Produk Darah UTD PMI Kota Surabaya

## Isi folder
| Berkas | Fungsi |
|---|---|
| `Proyek_Segmentasi_Permintaan_Darah.ipynb` | Pipeline lengkap, urutannya mengikuti Bab III laporan |
| `dashboard_app.py` | Dashboard Dash empat tab (Lampiran 12) |
| `requirements.txt` | Daftar pustaka Python |

## Cara menjalankan
1. `pip install -r requirements.txt`
2. Letakkan `PERMINTAAN DARAH RS 2026.xlsx` di folder yang sama dengan notebook (data mentah bersifat rahasia, jangan diunggah).
3. Jalankan seluruh sel notebook dari atas ke bawah (Run All).
4. Jalankan dashboard: `python dashboard_app.py`, lalu buka http://127.0.0.1:8050

## Keterkaitan dengan laporan
| Bagian notebook | Subbab laporan |
|---|---|
| 1. Pengumpulan data dan preprocessing | 3.1, 3.2.1 |
| 2. Pola permintaan | 3.2.2 – 3.2.4 |
| 3. Data warehouse dan OLAP | 3.4.1, Lampiran 12 |
| 4. Fitur dan standardisasi | 2.1.3, 2.1.4, 3.2.5, Listing 3.1 |
| 5. Evaluasi klaster dan bootstrap | 3.3.3, 3.5.2, Listing 3.3 |
| 6. Model akhir dan karakteristik klaster | 3.4.2 – 3.4.4, Listing 3.2 |
| 7. Validasi eksternal | 3.5.3 |
| 8. Pengujian fungsional | 2.9, 3.5.1 |
| 9. Visualisasi tambahan | Lampiran 11 |

## Perubahan dari notebook sebelumnya
- Sel diurutkan sesuai bab laporan dan diberi judul bagian; sel kosong dan sel `df.describe` yang tidak berfungsi dihapus.
- **Bug audit sel kosong diperbaiki:** baris `missing_by_col = {...}` di dalam perulangan mengosongkan hitungan setiap kali ada sel kosong, sehingga tabel "audit sel kosong per variabel" selalu kosong. Ditambahkan `assert` bahwa total per variabel sama dengan 91 sel kosong.
- **Label segmen disamakan dengan laporan** (S1 Intensitas Klinis Tinggi, S2 Reguler Berkelanjutan, S3 Dominan BPJS, S4 Permintaan Insidental). Sebelumnya model memakai label berbeda dengan dashboard sehingga warna dan kolom rekomendasi di dashboard tidak terisi.
- Ditambahkan sel pengujian TC-01 s.d. TC-11 (TC-10, dashboard berjalan, diuji dengan menjalankan `dashboard_app.py`).
- Urutan sel OLAP/BI dirapikan: sel visualisasi harus dijalankan sebelum sel yang menutup koneksi basis data.
- Pada dashboard, `app.run(jupyter_mode=...)` diganti `app.run(port=8050)` agar bisa dijalankan sebagai skrip.

## Catatan
- Kode diuji berjalan tanpa error dengan data tiruan berstruktur sama (688 baris, 58 rumah sakit). Angka hasil pada data aslimu mengikuti laporan.
- Keterangan pada judul grafik tertentu (misalnya "13 RS menguasai 80,06%") berupa teks tetap; ubah manual jika datamu berubah.
