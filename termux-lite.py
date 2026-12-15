#!/usr/bin/env python3
"""Termux-Lite: terminal bash asli dengan folder rumah 'termux-lite-storage'."""
import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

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


FOLDER = pilih_folder("termux-lite-storage")

# Konfigurasi bash: header, warna, cd, clear, dan pkg
RCFILE = r'''
TL_ROOT="$(builtin cd "$TL_DIR" && pwd -P)"
export HOME="$TL_ROOT"
export HISTFILE="$TL_ROOT/.bash_history"
HISTSIZE=2000
builtin cd "$TL_ROOT"

H=$'\e[1;92m'; C=$'\e[1;96m'; K=$'\e[1;93m'; M=$'\e[1;91m'; U=$'\e[1;95m'; R=$'\e[0m'

tl_header() {
    local lebar=${COLUMNS:-$(tput cols 2>/dev/null || echo 50)} garis
    printf -v garis '%*s' "$lebar" ''
    printf '%s\n' "${H}  ██╗        ${R}" \
                  "${H}  ╚██╗       ${R}" \
                  "${H}   ╚██╗      ${R}" \
                  "${H}   ██╔╝      ${R}" \
                  "${H}  ██╔╝ ${K}█████╗${R}" \
                  "${H}  ╚═╝  ${K}╚════╝${R}"
    printf '%s\n' "${C}  T E R M U X - L I T E${R}"
    printf '%s\n' "${U}${garis// /─}${R}"
}

clear() { command clear 2>/dev/null || printf '\e[H\e[2J\e[3J'; tl_header; }
reset() { command reset 2>/dev/null; clear; }
bind -x '"\C-l": clear'

tl_di_dalam() { case "$(pwd -P)/" in "$TL_ROOT"/*) return 0;; *) return 1;; esac; }

cd() {
    local lama="$PWD"
    if [ $# -eq 0 ]; then builtin cd "$TL_ROOT"; return; fi
    builtin cd "$@" || return
    if ! tl_di_dalam; then
        builtin cd "$lama"
        echo "${M}cd: tidak bisa keluar dari termux-lite-storage${R}" >&2
        return 1
    fi
}

tl_root_cmd() {
    if [ "$(id -u)" != 0 ] && command -v sudo >/dev/null; then sudo "$@"; else "$@"; fi
}

pkg() {
    # Di Termux asli, pakai pkg bawaan
    if type -P pkg >/dev/null && [ -n "$TERMUX_VERSION" ]; then command pkg "$@"; return; fi

    local aksi="$1"; [ $# -gt 0 ] && shift
    case "$aksi" in
        install|uninstall|remove|update|upgrade|search|list-installed) ;;
        *) echo "${K}Pakai: pkg install|uninstall|update|upgrade|search|list-installed [paket]${R}"; return 1;;
    esac
    [ "$aksi" = remove ] && aksi=uninstall

    if command -v apt-get >/dev/null; then
        case "$aksi" in
            install) tl_root_cmd apt-get install "$@";;
            uninstall) tl_root_cmd apt-get remove "$@";;
            update) tl_root_cmd apt-get update;;
            upgrade) tl_root_cmd apt-get update && tl_root_cmd apt-get upgrade;;
            search) apt-cache search "$@";;
            list-installed) apt list --installed;;
        esac
    elif command -v pacman >/dev/null; then
        case "$aksi" in
            install) tl_root_cmd pacman -S "$@";;
            uninstall) tl_root_cmd pacman -R "$@";;
            update) tl_root_cmd pacman -Sy;;
            upgrade) tl_root_cmd pacman -Syu;;
            search) pacman -Ss "$@";;
            list-installed) pacman -Q;;
        esac
    elif command -v dnf >/dev/null; then
        case "$aksi" in
            install) tl_root_cmd dnf install "$@";;
            uninstall) tl_root_cmd dnf remove "$@";;
            update) tl_root_cmd dnf makecache;;
            upgrade) tl_root_cmd dnf upgrade;;
            search) dnf search "$@";;
            list-installed) dnf list installed;;
        esac
    elif command -v brew >/dev/null; then
        case "$aksi" in
            list-installed) brew list;;
            *) brew "$aksi" "$@";;
        esac
    elif command -v winget >/dev/null; then
        case "$aksi" in
            update) winget source update;;
            upgrade) winget upgrade --all;;
            list-installed) winget list;;
            *) winget "$aksi" "$@";;
        esac
    else
        echo "${M}pkg: package manager tidak ditemukan di sistem ini${R}" >&2
        return 1
    fi
}

# Python virtual env di dalam storage, supaya 'pip install' tersimpan di sana
for f in "$TL_ROOT/.venv/bin/activate" "$TL_ROOT/.venv/Scripts/activate"; do
    [ -f "$f" ] && VIRTUAL_ENV_DISABLE_PROMPT=1 . "$f"
done

if ls --color=auto >/dev/null 2>&1; then alias ls='ls --color=auto'; else alias ls='ls -G'; fi
alias grep='grep --color=auto'
alias ll='ls -alF'

PROMPT_COMMAND='tl_di_dalam || builtin cd "$TL_ROOT"'
PS1='\[\e[1;92m\]\w\[\e[0m\] \[\e[1;93m\]\$\[\e[0m\] '

clear
echo "${C}Selamat datang!${R} Ketik ${K}exit${R} untuk keluar."
echo
'''


def cari_bash():
    if os.name != "nt":
        return shutil.which("bash")
    # Windows: pakai Git Bash (bukan bash.exe milik WSL di System32)
    for var in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
        dasar = os.environ.get(var)
        if not dasar:
            continue
        for sub in ("Git/bin/bash.exe", "Programs/Git/bin/bash.exe"):
            if (Path(dasar) / sub).is_file():
                return str(Path(dasar) / sub)
    return None


def main():
    bash = cari_bash()
    if not bash:
        sys.exit("bash tidak ditemukan. Di Windows, install dulu 'Git for Windows'.")

    FOLDER.mkdir(parents=True, exist_ok=True)

    venv = FOLDER / ".venv"
    gagal = FOLDER / ".venv-gagal"   # tanda: venv pernah gagal dibuat, jangan coba terus
    venv_ok = (venv / "bin" / "activate").is_file() or (venv / "Scripts" / "activate").is_file()
    if not venv_ok and not gagal.exists():
        if venv.exists():  # sisa pembuatan yang terputus
            shutil.rmtree(venv, ignore_errors=True)
        print("Menyiapkan Termux-Lite untuk pertama kali...")
        hasil = subprocess.run([sys.executable, "-m", "venv", str(venv)],
                               capture_output=True)
        if hasil.returncode != 0:
            shutil.rmtree(venv, ignore_errors=True)  # tetap jalan tanpa venv
            gagal.write_text("venv gagal dibuat; hapus file ini untuk mencoba lagi\n")
            print("Catatan: venv Python tidak bisa dibuat, lanjut tanpa venv.")

    rc = FOLDER / ".termuxliterc"
    rc.write_text(RCFILE, encoding="utf-8", newline="\n")

    env = dict(os.environ, TL_DIR=FOLDER.as_posix())
    # Ctrl+C ditangani oleh bash, bukan menutup Python
    signal.signal(signal.SIGINT, lambda *_: None)
    kode = subprocess.run([bash, "--rcfile", rc.as_posix(), "-i"], env=env).returncode
    # kode keluar dari perintah terakhir di shell bukan error skrip
    sys.exit(0 if kode < 126 else kode)


if __name__ == "__main__":
    try:
        main()
    except OSError as e:
        if e.errno == 28:
            sys.exit(f"Penyimpanan HP penuh ({FOLDER}). Kosongkan ruang dulu, lalu jalankan lagi.")
        sys.exit(f"Gagal menulis ke {FOLDER}: {e.strerror}")
