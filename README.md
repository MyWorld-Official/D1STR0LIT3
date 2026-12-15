# Linux-Lite 🐧📱

**Jalankan Debian, Ubuntu, Alpine, dan Arch Linux secara ringan, langsung dari HP (Termux) atau perangkat lain, hanya dengan satu skrip Python.**

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Termux](https://img.shields.io/badge/Termux-Android-black?logo=android)
![Status](https://img.shields.io/badge/status-aktif-brightgreen)

<!-- TODO: tambahkan screenshot atau GIF demo di sini, ini paling berpengaruh untuk menarik pengunjung
![Demo](docs/demo.gif)
-->

[🇮🇩 Bahasa Indonesia](#-bahasa-indonesia) · [🇬🇧 English](#-english)

---

## 🇮🇩 Bahasa Indonesia

### Apa itu Linux-Lite?

Linux-Lite adalah kumpulan skrip Python yang memudahkan kamu memakai distro Linux populer secara ringan, terutama di HP Android lewat Termux. Tidak perlu root, tidak perlu langkah rumit: jalankan skripnya, tunggu sampai selesai, lalu distro siap dipakai.

### Distro yang tersedia

| Distro | Skrip |
|--------|-------|
| Debian | `debian-lite.py` |
| Ubuntu | `ubuntu-lite.py` |
| Alpine | `alpine-lite.py` |
| Arch Linux | `arch-lite.py` |
| Termux (versi lite) | `termux-lite.py` |

### Instalasi cepat (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python git -y

git clone https://github.com/MyWorld-Official/Linux-Lite.git
cd Linux-Lite
```

### Cara pakai

Pilih distro yang kamu mau, lalu jalankan skripnya dan tunggu sampai selesai:

```bash
python debian-lite.py     # Debian
python ubuntu-lite.py     # Ubuntu
python alpine-lite.py     # Alpine
python arch-lite.py       # Arch Linux
```

<!-- TODO: tulis cara masuk ke distro setelah instalasi selesai (perintah yang dipakai) -->

### Kenapa Linux-Lite?

- 🪶 **Ringan:** cocok untuk HP dan perangkat dengan spesifikasi rendah
- ⚡ **Praktis:** satu skrip Python per distro
- 📱 **Ramah HP:** dibuat dengan Termux di Android sebagai target utama
- 🇮🇩 **Dibuat oleh pengembang Indonesia**

### Persyaratan

- Python 3
- Koneksi internet saat instalasi
- Ruang penyimpanan kosong secukupnya <!-- TODO: isi perkiraan ukuran per distro -->

### Kontribusi

Ada ide atau menemukan bug? Buka [Issue](https://github.com/MyWorld-Official/Linux-Lite/issues) atau kirim Pull Request. Semua kontribusi diterima, termasuk perbaikan dokumentasi dan usulan distro baru.

### Lisensi

<!-- TODO: tambahkan file LICENSE (disarankan MIT), lalu ubah baris ini -->
Lisensi: MIT

⭐ Kalau proyek ini berguna, beri bintang di GitHub supaya lebih banyak orang menemukannya!

---

## 🇬🇧 English

### What is Linux-Lite?

Linux-Lite is a set of Python scripts that let you run popular Linux distributions in a lightweight way, especially on Android phones through Termux. Run a script, wait until it finishes, and your distro is ready to use.

### Available distros

Debian, Ubuntu, Alpine, Arch Linux, plus a lite Termux setup (see the table above for script names).

### Quick start (Termux)

```bash
pkg update && pkg upgrade -y
pkg install python git -y

git clone https://github.com/MyWorld-Official/Linux-Lite.git
cd Linux-Lite
python debian-lite.py    # or ubuntu-lite.py, alpine-lite.py, arch-lite.py
```

### Contributing

Issues and pull requests are welcome.

### License

MIT (see `LICENSE`).
