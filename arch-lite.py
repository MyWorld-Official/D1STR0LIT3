#!/usr/bin/env python3
"""Arch-Lite tanpa Docker, data tersimpan di 'arch-lite-storage'.

Di HP (Termux) : memakai proot-distro  ->  python arch-lite.py
Di VPS/PC Linux: memakai bash sistem   ->  python3 arch-lite.py
"""
import os
import platform
import shutil
import signal
import subprocess
import sys
from pathlib import Path

ALIAS = "archlinux"            # nama distro di proot-distro
NAMA = "arch-lite"          # nama instalasi lokal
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


FOLDER = pilih_folder("arch-lite-storage")
DALAM = "/arch-lite-storage"  # lokasi folder di dalam proot
JUDUL = "A R C H - L I T E"
WARNA = "94"             # warna logo (kode ANSI)
RC = ".archliterc"
LOGO_FILE = ".archlite-logo"
PAKET_BASH = None          # perintah memasang bash bila distro tidak punya
SETUP = r"""
sed -i 's/^CheckSpace/#CheckSpace/' /etc/pacman.conf 2>/dev/null
if pacman -Sy 2>&1 | grep -qi landlock; then
    grep -q '^DisableSandbox' /etc/pacman.conf || sed -i '/^\[options\]/a DisableSandbox' /etc/pacman.conf
fi
pacman-key --init
pacman-key --populate archlinuxarm 2>/dev/null || pacman-key --populate archlinux
"""                # skrip setup sekali jalan di dalam distro (atau None)

LOGO = r"""          /\
         /  \
        /    \
       /      \
      /   ,,   \
     /   |  |   \
    /   _;  ;_   \
   /  ,-'    `-,  \
  / ,'          `, \
 /-'              `-\
"""

RCFILE = r"""
TL_ROOT="${TL_ROOT:-/arch-lite-storage}"
export HOME="$TL_ROOT" HISTFILE="$TL_ROOT/.bash_history"
[ -f /etc/bash.bashrc ] && . /etc/bash.bashrc
builtin cd "$TL_ROOT"
shopt -s checkwinsize; (:)

W=$'\e[1;'"${TL_WARNA:-97}"'m'; C=$'\e[1;96m'; K=$'\e[1;93m'; M=$'\e[1;91m'; U=$'\e[1;95m'; R=$'\e[0m'

tl_header() {
    local garis baris
    printf -v garis '%*s' "${COLUMNS:-50}" ''
    echo
    while IFS= read -r baris; do printf '%s%s%s\n' "$W" "$baris" "$R"; done < "$TL_ROOT/.archlite-logo"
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
        echo "${M}cd: tidak bisa keluar dari arch-lite-storage${R}" >&2
        return 1
    fi
}

tl_root_cmd() {
    if [ "$(id -u)" != 0 ] && command -v sudo >/dev/null; then sudo "$@"; else "$@"; fi
}

pkg() {
    local aksi="$1"; [ $# -gt 0 ] && shift
    case "$aksi" in
        install|uninstall|remove|update|upgrade|search|list-installed) ;;
        *) echo "${K}Pakai: pkg install|uninstall|update|upgrade|search|list-installed [paket]${R}"; return 1;;
    esac
    [ "$aksi" = remove ] && aksi=uninstall
    if ! command -v pacman >/dev/null; then
        echo "${M}pkg: pacman tidak ditemukan di sistem ini${R}" >&2
        return 1
    fi
    case "$aksi" in
        install) tl_root_cmd pacman -S "$@";;
        uninstall) tl_root_cmd pacman -R "$@";;
        update) tl_root_cmd pacman -Sy;;
        upgrade) tl_root_cmd pacman -Syu;;
        search) pacman -Ss "$@";;
        list-installed) pacman -Q;;
    esac
}

alias ls='ls --color=auto'
alias ll='ls -alF'
alias grep='grep --color=auto'

PROMPT_COMMAND='tl_di_dalam || builtin cd "$TL_ROOT"'
PS1='\[\e[1;92m\]\u@lite\[\e[0m\]:\[\e[1;94m\]\w\[\e[0m\]\$ '

clear
"""


def di_termux():
    return "com.termux" in os.environ.get("PREFIX", "")


def terpasang(nama):
    """Cek lewat proot-distro sendiri, supaya tidak bergantung pada lokasi folder
    (berbeda antar versi proot-distro)."""
    r = subprocess.run(["proot-distro", "login", nama, "--", "true"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0


def kandidat_image():
    """Image resmi 'archlinux' hanya ada untuk amd64; HP ARM memakai Arch Linux ARM."""
    if platform.machine().lower() in ("aarch64", "arm64", "armv8l", "armv7l", "arm"):
        return ["lopsided/archlinux:latest", "menci/archlinuxarm:latest"]
    return [ALIAS]


def jalankan_proot(nama, *args):
    return subprocess.run(["proot-distro", "login", nama, "--", *args]).returncode


def pasang():
    """Mengembalikan nama instalasi proot-distro. Aman dipanggil berulang kali."""
    for nama in (NAMA, ALIAS):
        if terpasang(nama):
            return nama

    print("Mengunduh Arch (pertama kali perlu internet)...")
    for img in kandidat_image():
        print(f"Mencoba image: {img}")
        for opsi in ("--name", "--override-alias"):  # nama opsi beda antar versi proot-distro
            subprocess.run(["proot-distro", "install", img, opsi, NAMA])
            if terpasang(NAMA):
                return NAMA
    # proot-distro versi lama tidak punya --override-alias
    subprocess.run(["proot-distro", "install", ALIAS])
    if terpasang(ALIAS):
        return ALIAS
    sys.exit("Gagal memasang Arch. Cek koneksi, atau coba: pkg upgrade proot-distro")


def siapkan(nama):
    """Pasang bash dan jalankan setup awal. Setiap langkah dilewati kalau sudah beres."""
    ada_bash = subprocess.run(["proot-distro", "login", nama, "--", "sh", "-c", "command -v bash"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if PAKET_BASH and not ada_bash:
        print("Memasang bash di dalam Arch...")
        if jalankan_proot(nama, *PAKET_BASH) != 0:
            sys.exit("Gagal memasang bash")

    if SETUP:
        tanda = FOLDER / ".arch-setup-siap"
        if not tanda.exists():
            print("Menyiapkan Arch (sekali saja)...")
            if jalankan_proot(nama, "bash", "-c", SETUP) == 0:
                tanda.write_text("ok\n")
            else:
                print("Peringatan: setup belum sempurna, akan dicoba lagi saat dibuka berikutnya.")


def pakai_proot():
    if not shutil.which("proot-distro"):
        print("Memasang proot-distro...")
        if subprocess.run(["pkg", "install", "-y", "proot-distro"]).returncode != 0:
            sys.exit("Gagal memasang proot-distro. Coba: pkg update")

    nama = pasang()
    siapkan(nama)

    return subprocess.run([
        "proot-distro", "login", nama,
        "--bind", f"{FOLDER}:{DALAM}",
        "--env", f"TL_NAMA={JUDUL}",
        "--env", f"TL_WARNA={WARNA}",
        "--env", f"TL_ROOT={DALAM}",
        "--", "bash", "--rcfile", f"{DALAM}/{RC}", "-i",
    ]).returncode


def pakai_sistem():
    bash = shutil.which("bash")
    if os.name == "nt" or not bash:
        sys.exit("Skrip ini untuk Termux atau Linux.")
    env = dict(os.environ, TL_ROOT=str(FOLDER), TL_NAMA=JUDUL, TL_WARNA=WARNA)
    return subprocess.run([bash, "--rcfile", str(FOLDER / RC), "-i"], env=env).returncode


def main():
    FOLDER.mkdir(parents=True, exist_ok=True)
    (FOLDER / RC).write_text(RCFILE, encoding="utf-8", newline="\n")
    (FOLDER / LOGO_FILE).write_text(LOGO, encoding="utf-8", newline="\n")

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
