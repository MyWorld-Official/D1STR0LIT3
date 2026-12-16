<div align="center">

# 🐧 D1STR0LiT3 / DISTROLITE V1.0

### Linux lengkap di HP kamu, dari satu skrip Python.

Pasang **Debian**, **Ubuntu**, **Alpine**, atau **Arch Linux** secara ringan lewat **Termux** di Android.

[![Stars](https://img.shields.io/github/stars/MyWorld-Official/D1str0Lit3?style=for-the-badge&logo=github&color=yellow)](https://github.com/MyWorld-Official/D1str0Lit3/stargazers)
[![Forks](https://img.shields.io/github/forks/MyWorld-Official/D1str0Lit3?style=for-the-badge&logo=github&color=blue)](https://github.com/MyWorld-Official/D1str0Lit3/network/members)
[![Issues](https://img.shields.io/github/issues/MyWorld-Official/D1str0Lit3?style=for-the-badge&color=red)](https://github.com/MyWorld-Official/D1str0Lit3/issues)
![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Termux](https://img.shields.io/badge/Termux-Android-000000?style=for-the-badge&logo=android&logoColor=3DDC84)

[🌐 Website](https://d1str0lit3.vercel.app/) · [🚀 Mulai Cepat](#-mulai-cepat) · [🐧 Distro](#-distro-yang-tersedia) · [🐛 Lapor Bug](https://github.com/MyWorld-Official/D1str0Lit3/issues)

</div>

---

## 📑 Daftar Isi

- [Tentang](#-tentang)
- [Tampilan](#-tampilan)
- [Distro yang tersedia](#-distro-yang-tersedia)
- [Mulai cepat](#-mulai-cepat)
- [Instal langkah demi langkah](#-instal-langkah-demi-langkah)
- [Keluar dari distro](#-keluar-dari-distro)
- [Masalah umum](#-masalah-umum)
- [Kontribusi](#-kontribusi)

---

## ✨ Tentang

D1str0Lit3 adalah kumpulan skrip Python untuk menjalankan distro Linux di HP Android lewat Termux. Tidak ada konfigurasi panjang: pilih skrip, jalankan, tunggu sampai selesai.

| | |
| --- | --- |
| ⚡ **Ringan** | Dibuat untuk HP dan perangkat dengan spesifikasi sederhana. |
| 📜 **Satu skrip per distro** | Pilih skripnya, jalankan, selesai. |
| 🆓 **Gratis dan terbuka** | Semua kode bisa dilihat dan dipelajari di repo ini. |

---

## 📸 Tampilan

<div align="center">

<table>
  <tr>
    <td align="center"><img src="debian.png" width="190" alt="Debian-Lite"><br><b>Debian</b></td>
    <td align="center"><img src="ubuntu.png" width="190" alt="Ubuntu-Lite"><br><b>Ubuntu</b></td>
    <td align="center"><img src="alpine.png" width="190" alt="Alpine-Lite"><br><b>Alpine</b></td>
  </tr>
  <tr>
    <td align="center"><img src="arch.png" width="190" alt="Arch-Lite"><br><b>Arch Linux</b></td>
    <td align="center"><img src="termux.png" width="190" alt="Termux-Lite"><br><b>Termux Lite</b></td>
    <td></td>
  </tr>
</table>

</div>

---

## 🐧 Distro yang tersedia

| Distro | Skrip | Perintah |
| :--- | :--- | :--- |
| 🌀 Debian | `debian-lite.py` | `python debian-lite.py` |
| 🟠 Ubuntu | `ubuntu-lite.py` | `python ubuntu-lite.py` |
| 🏔️ Alpine | `alpine-lite.py` | `python alpine-lite.py` |
| 🔷 Arch Linux | `arch-lite.py` | `python arch-lite.py` |
| 💻 Termux Lite | `termux-lite.py` | `python termux-lite.py` |

---

## 🚀 Mulai cepat

Buka Termux, lalu salin dan tempel semuanya sekaligus (contoh: Ubuntu):

```bash
pkg update && pkg upgrade -y && pkg install python git -y
git clone https://github.com/MyWorld-Official/D1str0Lit3.git
cd D1str0Lit3
python ubuntu-lite.py
```

Mau distro lain? Ganti baris terakhir dengan skrip dari [tabel distro](#-distro-yang-tersedia).

---

## 🛠️ Instal langkah demi langkah

> [!TIP]
> Pastikan HP terhubung ke internet selama proses instal.

**1️⃣ Perbarui Termux dan pasang Python serta Git**

Git dipakai untuk mengunduh proyek, Python untuk menjalankan skripnya.

```bash
pkg update && pkg upgrade -y
pkg install python git -y
```

**2️⃣ Clone repositori dari GitHub**

Perintah ini mengunduh semua skrip D1str0Lit3 ke HP kamu.

```bash
git clone https://github.com/MyWorld-Official/D1str0Lit3.git
```

**3️⃣ Masuk ke folder proyek**

```bash
cd D1str0Lit3
```

**4️⃣ Jalankan skrip distro pilihanmu**

Contoh di bawah memasang Ubuntu. Tunggu sampai prosesnya selesai.

```bash
python ubuntu-lite.py
```

---

## 🚪 Keluar dari distro

Ketik `exit` lalu tekan Enter.

---

## 🩺 Masalah umum

<details>
<summary><b><code>python: command not found</code></b></summary>

Python belum terpasang. Jalankan:

```bash
pkg install python -y
```
</details>

<details>
<summary><b><code>git: command not found</code></b></summary>

Git belum terpasang. Jalankan:

```bash
pkg install git -y
```
</details>

<details>
<summary><b>Gagal mengunduh atau <code>git clone</code> error</b></summary>

Periksa koneksi internet, lalu coba perbarui paket Termux dan ulangi:

```bash
pkg update && pkg upgrade -y
```
</details>

<details>
<summary><b>Skrip tidak ditemukan</b></summary>

Pastikan kamu sudah masuk ke folder proyek dengan `cd D1str0Lit3`, lalu cek daftar file dengan `ls`.
</details>

Masalah lain? [Buka Issue](https://github.com/MyWorld-Official/D1str0Lit3/issues) dan ceritakan langkah yang kamu lakukan.

---

## 🤝 Kontribusi

Kontribusi sangat terbuka!

1. Fork repo ini
2. Buat branch baru: `git checkout -b fitur-baru`
3. Commit perubahanmu: `git commit -m "Tambah fitur baru"`
4. Push ke branch: `git push origin fitur-baru`
5. Buka **Pull Request**

Punya ide atau menemukan bug? Buka [Issue](https://github.com/MyWorld-Official/D1str0Lit3/issues).

---

## ⭐ Dukung proyek ini

Kalau D1str0Lit3 berguna buatmu, kasih ⭐ di GitHub dan bagikan ke teman yang suka Termux.

[![Star History Chart](https://api.star-history.com/svg?repos=MyWorld-Official/D1str0Lit3&type=Date)](https://star-history.com/#MyWorld-Official/D1str0Lit3&Date)

<div align="center">

Dibuat dengan ❤️ oleh [MyWorld-Official](https://github.com/MyWorld-Official)

</div>
