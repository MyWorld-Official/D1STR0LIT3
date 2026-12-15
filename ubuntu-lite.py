#!/usr/bin/env python3
"""Ubuntu-Lite tanpa Docker, data tersimpan di 'ubuntu-lite-storage'.

Di HP (Termux) : memakai proot-distro  ->  python ubuntu-lite.py
Di VPS/PC Linux: memakai bash sistem   ->  python3 ubuntu-lite.py
"""
import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

IMAGE = "ubuntu:24.04"
def pilih_folder(nama):
    """Data disimpan di folder di samping skrip; cadangannya ~/.lite-linux di Termux."""
    atur = os.environ.get("LITE_LINUX_DIR")   # opsional: paksa lokasi data
    if atur:
        return Path(atur).expanduser().resolve() / nama
    dasar = Path(__file__).resolve().parent
    folder = dasar / nama
    try:
        folder.mkdir(parents=True, exist_ok=True)
        uji = folder / ".uji-tulis"
        uji.write_text("ok")
        uji.unlink()
        return folder
    except OSError:
        pass
    # Cadangan: kalau folder di samping skrip tidak bisa dipakai (penyimpanan bersama
    # Android sering menolak), pakai home Termux.
    if "com.termux" in os.environ.get("PREFIX", ""):
        return Path.home() / ".lite-linux" / nama
    return folder


FOLDER = pilih_folder("ubuntu-lite-storage")
DALAM = "/ubuntu-lite-storage"   # lokasi folder di dalam proot

RCFILE = r'''
TL_ROOT="${TL_ROOT:-/ubuntu-lite-storage}"
export HOME="$TL_ROOT" HISTFILE="$TL_ROOT/.bash_history"
[ -f /etc/bash.bashrc ] && . /etc/bash.bashrc
builtin cd "$TL_ROOT"
shopt -s checkwinsize; (:)

O=$'\e[1;38;5;208m'; W=$'\e[1;97m'; M=$'\e[1;91m'; C=$'\e[1;96m'; U=$'\e[1;95m'; R=$'\e[0m'

tl_header() {
    local garis baris
    printf -v garis '%*s' "${COLUMNS:-50}" ''
    echo
    while IFS= read -r baris; do printf '%s\n' "$baris"; done < "$TL_ROOT/.ubuntulite-logo"
    echo
    printf '%s\n' "${C}  ${TL_NAMA}${R}"
    printf '%s\n' "${U}${garis// /─}${R}"
}

clear() { printf '\e[H\e[2J\e[3J'; tl_header; }
reset() { command reset 2>/dev/null; clear; }
bind -x '"\C-l": clear'

tl_di_dalam() { case "$(pwd -P)/" in "$TL_ROOT"/*) return 0;; *) return 1;; esac; }

cd() {
    local lama="$PWD"
    if [ $# -eq 0 ]; then builtin cd "$TL_ROOT"; return; fi
    builtin cd "$@" || return
    if ! tl_di_dalam; then
        builtin cd "$lama"
        echo "${M}cd: tidak bisa keluar dari ubuntu-lite-storage${R}" >&2
        return 1
    fi
}

alias ls='ls --color=auto'
alias ll='ls -alF'
alias grep='grep --color=auto'

PROMPT_COMMAND='tl_di_dalam || builtin cd "$TL_ROOT"'
PS1='\[\e[1;92m\]root@lite\[\e[0m\]:\[\e[1;94m\]\w\[\e[0m\]# '

clear
'''


def buat_logo():
    """Logo asli Ubuntu (Circle of Friends): lingkaran oranye, cincin putih, tiga titik putih.
    Digambar dengan karakter setengah blok (truecolor)."""
    import math
    n = 40
    c = n / 2
    R, r0, tebal, rd, celah = 19.3, 11.5, 2.6, 3.3, 4.9
    titik = [(c + r0 * math.cos(math.radians(a)), c + r0 * math.sin(math.radians(a)))
             for a in (180, 300, 60)]

    def warna(x, y):
        px, py = x + .5, y + .5
        jarak = math.hypot(px - c, py - c)
        if jarak > R:
            return None
        for dx, dy in titik:
            d = math.hypot(px - dx, py - dy)
            if d <= rd:
                return (255, 255, 255)
            if d <= celah:
                return (233, 84, 32)
        if abs(jarak - r0) <= tebal / 2:
            return (255, 255, 255)
        return (233, 84, 32)

    fg = lambda k: "\x1b[38;2;%d;%d;%dm" % k
    bg = lambda k: "\x1b[48;2;%d;%d;%dm" % k
    baris = []
    for y in range(0, n, 2):
        out = ""
        for x in range(n):
            atas, bawah = warna(x, y), warna(x, y + 1)
            if atas is None and bawah is None:
                out += " "
            elif atas == bawah:
                out += fg(atas) + "\u2588"
            elif atas is None:
                out += fg(bawah) + "\u2584"
            elif bawah is None:
                out += fg(atas) + "\u2580"
            else:
                out += fg(atas) + bg(bawah) + "\u2580"
            out += "\x1b[0m"
        baris.append(out.rstrip())
    return "\n".join(baris) + "\n"


def di_termux():
    return "com.termux" in os.environ.get("PREFIX", "")


def terpasang(nama):
    """Cek lewat proot-distro sendiri, supaya tidak bergantung pada lokasi folder
    (berbeda antar versi proot-distro)."""
    r = subprocess.run(["proot-distro", "login", nama, "--", "true"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0


def pasang():
    """Mengembalikan nama instalasi proot-distro. Aman dipanggil berulang kali."""
    nama = "ubuntu-lite"
    for n in (nama, "ubuntu"):
        if terpasang(n):
            return n

    print("Mengunduh Ubuntu (pertama kali perlu internet)...")
    percobaan = [
        ([IMAGE, "--name", nama], nama),
        ([IMAGE, "--override-alias", nama], nama),
        (["ubuntu", "--override-alias", nama], nama),
        (["ubuntu"], "ubuntu"),   # proot-distro versi lama
    ]
    for args, hasil in percobaan:
        subprocess.run(["proot-distro", "install", *args])
        if terpasang(hasil):
            return hasil
    sys.exit("Gagal memasang Ubuntu. Cek koneksi, atau coba: pkg upgrade proot-distro")


def pakai_proot():
    if not shutil.which("proot-distro"):
        print("Memasang proot-distro...")
        if subprocess.run(["pkg", "install", "-y", "proot-distro"]).returncode != 0:
            sys.exit("Gagal memasang proot-distro. Coba: pkg update")

    nama = pasang()

    return subprocess.run([
        "proot-distro", "login", nama,
        "--bind", f"{FOLDER}:{DALAM}",
        "--env", "TL_NAMA=U B U N T U - L I T E",
        "--", "bash", "--rcfile", f"{DALAM}/.ubuntuliterc", "-i",
    ]).returncode


def pakai_sistem():
    bash = shutil.which("bash")
    if os.name == "nt" or not bash:
        sys.exit("Skrip ini untuk Termux atau Linux.")
    env = dict(os.environ, TL_ROOT=str(FOLDER), TL_NAMA="U B U N T U - L I T E")
    return subprocess.run([bash, "--rcfile", str(FOLDER / ".ubuntuliterc"), "-i"],
                          env=env).returncode


def main():
    FOLDER.mkdir(parents=True, exist_ok=True)
    (FOLDER / ".ubuntuliterc").write_text(RCFILE, encoding="utf-8", newline="\n")
    (FOLDER / ".ubuntulite-logo").write_text(buat_logo(), encoding="utf-8", newline="\n")

    # Ctrl+C ditangani oleh bash, bukan menutup Python
    signal.signal(signal.SIGINT, lambda *_: None)
    kode = pakai_proot() if di_termux() else pakai_sistem()
    # kode keluar dari perintah terakhir di shell bukan error skrip
    sys.exit(0 if kode < 126 else kode)


if __name__ == "__main__":
    try:
        main()
    except OSError as e:
        if e.errno == 28:
            sys.exit(f"Penyimpanan HP penuh ({FOLDER}). Kosongkan ruang dulu, lalu jalankan lagi.")
        sys.exit(f"Gagal menulis ke {FOLDER}: {e.strerror}")
