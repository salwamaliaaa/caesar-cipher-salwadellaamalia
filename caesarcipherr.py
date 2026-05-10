"""
=============================================================
  CAESAR CIPHER — Analisis Kriptografi & Matematika Diskrit
  Nama    : [Nama Kamu]
  NIM     : [NIM Kamu]
  Matkul  : Matematika Diskrit
=============================================================

KONSEP MATEMATIKA DISKRIT YANG DIIMPLEMENTASIKAN:
  Bab 1 – Logika     : Proposisi IF-THEN untuk validasi karakter & pilihan menu
  Bab 2 – Himpunan   : Σ = {A..Z, a..z} sebagai ruang karakter valid
  Bab 3 – Fungsi     : f(x) = enkripsi (injektif + surjektif = bijektif)
                        f⁻¹(x) = dekripsi (fungsi invers dari enkripsi)
  Bab 4 – Algoritma  : Iterasi O(n) dengan loop per karakter
  Bab 5 – Modular    : c ≡ (p + k) mod 26  (enkripsi)
                        p ≡ (c - k) mod 26  (dekripsi)
"""

import string
import os

# ─────────────────────────────────────────────────────────────
# KONSTANTA — Himpunan karakter valid (Bab 2: Himpunan)
# Σ_upper = {A, B, C, ..., Z}
# Σ_lower = {a, b, c, ..., z}
# ─────────────────────────────────────────────────────────────
SIGMA_UPPER = string.ascii_uppercase   # himpunan huruf kapital
SIGMA_LOWER = string.ascii_lowercase   # himpunan huruf kecil
MODULUS     = 26                       # |Σ| = 26 (jumlah elemen alfabet)


# ─────────────────────────────────────────────────────────────
# FUNGSI ENKRIPSI
# Matematika: c ≡ (p + k) mod 26
# Bab 3 – Fungsi injektif: setiap plaintext punya ciphertext unik
# Bab 5 – Aritmetika modular: pergeseran melingkar dalam Z₂₆
# ─────────────────────────────────────────────────────────────
def encrypt(plaintext: str, shift: int) -> str:
    """
    Mengenkripsi plaintext menggunakan Caesar Cipher.
    f : Σ* → Σ*  (fungsi dari string ke string)
    Untuk setiap karakter p:
        Jika p ∈ Σ_upper → c = (ord(p) - ord('A') + shift) mod 26 + ord('A')
        Jika p ∈ Σ_lower → c = (ord(p) - ord('a') + shift) mod 26 + ord('a')
        Jika p ∉ Σ       → c = p  (karakter non-alfabet tidak diubah)
    """
    ciphertext = []

    for char in plaintext:

        
        if char in SIGMA_UPPER:  # p ∈ Σ_upper
            base  = ord('A')
            index = ord(char) - base                     # posisi dalam Z₂₆
            new_index = (index + shift) % MODULUS        # Bab 5: mod 26
            ciphertext.append(chr(new_index + base))

        
        elif char in SIGMA_LOWER:  # p ∈ Σ_lower
            base  = ord('a')
            index = ord(char) - base
            new_index = (index + shift) % MODULUS        # Bab 5: mod 26
            ciphertext.append(chr(new_index + base))

        else:
            ciphertext.append(char)                      

    return ''.join(ciphertext)


# ─────────────────────────────────────────────────────────────
# FUNGSI DEKRIPSI
# Matematika: p ≡ (c - k) mod 26
# Bab 3 – Fungsi invers: f⁻¹(f(x)) = x
# Dekripsi = enkripsi dengan shift = (26 - k) mod 26
# ─────────────────────────────────────────────────────────────
def decrypt(ciphertext: str, shift: int) -> str:
    """
    Mendekripsi ciphertext menggunakan Caesar Cipher.
    f⁻¹ : Σ* → Σ*  (kebalikan dari fungsi enkripsi)
    Karena fungsi enkripsi bersifat bijektif, invers selalu ada.
    Trik: dekripsi = enkripsi dengan shift negatif → (26 - shift) mod 26
    """
    inverse_shift = (MODULUS - shift) % MODULUS  
    return encrypt(ciphertext, inverse_shift)     


# ─────────────────────────────────────────────────────────────
# FUNGSI BRUTE-FORCE (Analisis Kelemahan Cipher)
# Menampilkan seluruh 26 kemungkinan shift (|Z₂₆| = 26)
# Bab 2 – Himpunan: ruang kunci K = {0, 1, 2, ..., 25}
# ─────────────────────────────────────────────────────────────
def brute_force(ciphertext: str) -> None:
    """
    Menampilkan semua kemungkinan dekripsi untuk semua nilai shift ∈ K.
    |K| = 26 → kompleksitas O(26·n) = O(n)
    """
    print("\n" + "="*60)
    print("  BRUTE-FORCE — Semua Kemungkinan Shift (K = Z₂₆)")
    print("="*60)
    for k in range(MODULUS):          
        result = decrypt(ciphertext, k)
        print(f"  Shift {k:2d} : {result}")
    print("="*60)


# ─────────────────────────────────────────────────────────────
# FUNGSI ANALISIS FREKUENSI
# Menghitung distribusi frekuensi kemunculan setiap huruf
# Bab 2 – Relasi: pemetaan karakter → frekuensi (relasi fungsi)
# ─────────────────────────────────────────────────────────────
def frequency_analysis(text: str) -> dict:
    """
    Menghitung frekuensi kemunculan setiap karakter alfabet.
    Relasi R: Σ → ℕ₀  (memetakan karakter ke bilangan cacah)
    """
    freq = {}
    for char in text.upper():
        if char in SIGMA_UPPER:           # Bab 1: kondisi logis
            freq[char] = freq.get(char, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))


# ─────────────────────────────────────────────────────────────
# FUNGSI VERIFIKASI MATEMATIS
# Membuktikan sifat bijektif: decrypt(encrypt(p, k), k) = p
# Bab 3 – Fungsi: komposisi f⁻¹ ∘ f = id (fungsi identitas)
# ─────────────────────────────────────────────────────────────
def verify_bijection(plaintext: str, shift: int) -> bool:
    """
    Memverifikasi sifat bijektif fungsi enkripsi-dekripsi.
    Teorema: ∀ p ∈ Σ*, ∀ k ∈ K: decrypt(encrypt(p, k), k) = p
    """
    cipher  = encrypt(plaintext, shift)
    decoded = decrypt(cipher, shift)
    return decoded == plaintext           # Bab 1: proposisi persamaan


# ─────────────────────────────────────────────────────────────
# FUNGSI TAMPILAN & UTILITAS
# ─────────────────────────────────────────────────────────────
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║         CAESAR CIPHER — Matematika Diskrit               ║")
    print("║         Implementasi dengan Analisis Konsep MatDis       ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  Konsep: Logika | Himpunan | Fungsi | Modular | Algoritma║")
    print("╚══════════════════════════════════════════════════════════╝")


def print_menu():
    print("\n┌─────────────────────────────────┐")
    print("│           MENU UTAMA            │")
    print("├─────────────────────────────────┤")
    print("│  [1] Enkripsi Pesan             │")
    print("│  [2] Dekripsi Pesan             │")
    print("│  [3] Brute-Force Semua Shift    │")
    print("│  [4] Analisis Frekuensi         │")
    print("│  [5] Verifikasi Bijektif        │")
    print("│  [6] Demo Otomatis              │")
    print("│  [0] Keluar                     │")
    print("└─────────────────────────────────┘")


def get_shift_input() -> int:
    """
    Validasi input shift ∈ K = {1, 2, ..., 25}.
    Bab 1 – Logika: proposisi validasi range bilangan bulat.
    """
    while True:
        try:
            k = int(input("  Masukkan nilai shift (1–25): "))
            if 1 <= k <= 25:              # Bab 1: kondisi logis k ∈ K
                return k
            else:
                print("  ⚠  Shift harus antara 1 dan 25!")
        except ValueError:
            print("  ⚠  Input tidak valid, masukkan angka!")


def show_math_detail(plaintext: str, ciphertext: str, shift: int, mode: str):
    """
    Menampilkan detail matematika untuk setiap karakter.
    Memperlihatkan rumus modular secara eksplisit.
    """
    print("\n  ── Detail Matematika Per Karakter ──")
    print(f"  {'Char':^6} {'Posisi':^8} {'Operasi':^22} {'Hasil':^8} {'Output':^6}")
    print("  " + "─"*54)

    for p, c in zip(plaintext, ciphertext):
        if p.isalpha():
            base  = ord('A') if p.isupper() else ord('a')
            pos_p = ord(p.upper()) - ord('A')
            pos_c = ord(c.upper()) - ord('A')
            if mode == "encrypt":
                ops = f"({pos_p} + {shift}) mod 26 = {pos_c}"
            else:
                inv = (MODULUS - shift) % MODULUS
                ops = f"({pos_p} - {shift} + 26) mod 26 = {pos_c}"
            print(f"  {p:^6} {pos_p:^8} {ops:^22} {pos_c:^8} {c:^6}")


def demo_mode():
    """Demo otomatis menampilkan semua fitur dengan contoh."""
    print("\n" + "="*60)
    print("  DEMO OTOMATIS — Caesar Cipher")
    print("="*60)

    plaintext = "Hello World! Ini adalah Demo Caesar Cipher."
    shift     = 7

    print(f"\n  Plaintext  : {plaintext}")
    print(f"  Shift (k)  : {shift}")

    cipher = encrypt(plaintext, shift)
    print(f"\n  Ciphertext : {cipher}")
    print(f"  Formula    : c ≡ (p + {shift}) mod 26")

    plain_back = decrypt(cipher, shift)
    print(f"\n  Dekripsi   : {plain_back}")
    print(f"  Formula    : p ≡ (c - {shift} + 26) mod 26")

    is_ok = verify_bijection(plaintext, shift)
    print(f"\n  Verifikasi Bijektif: {'✓ VALID — f⁻¹(f(p)) = p terbukti' if is_ok else '✗ ERROR'}")

    freq = frequency_analysis(cipher)
    print(f"\n  Frekuensi Karakter Ciphertext (5 teratas):")
    for i, (ch, count) in enumerate(list(freq.items())[:5]):
        bar = "█" * count
        print(f"    {ch}: {bar} ({count})")

    print("\n" + "="*60)


# ─────────────────────────────────────────────────────────────
# PROGRAM UTAMA — Main Loop
# Bab 4 – Algoritma: struktur kontrol menu berbasis pilihan
# ─────────────────────────────────────────────────────────────
def main():
    print_banner()

    while True:   # Bab 4: loop utama program
        print_menu()
        choice = input("  Pilih menu: ").strip()

        # Bab 1 – Logika: rangkaian IF-ELIF-ELSE (rantai kondisional)
        if choice == '1':
            print("\n── ENKRIPSI ──")
            pesan = input("  Masukkan plaintext : ")
            k     = get_shift_input()
            hasil = encrypt(pesan, k)
            print(f"\n  Plaintext  : {pesan}")
            print(f"  Ciphertext : {hasil}")
            print(f"  Rumus      : c ≡ (p + {k}) mod 26")
            show_math_detail(pesan, hasil, k, "encrypt")

        elif choice == '2':
            print("\n── DEKRIPSI ──")
            cipher = input("  Masukkan ciphertext : ")
            k      = get_shift_input()
            hasil  = decrypt(cipher, k)
            print(f"\n  Ciphertext : {cipher}")
            print(f"  Plaintext  : {hasil}")
            print(f"  Rumus      : p ≡ (c - {k} + 26) mod 26")
            show_math_detail(cipher, hasil, k, "decrypt")

        elif choice == '3':
            print("\n── BRUTE-FORCE ──")
            cipher = input("  Masukkan ciphertext : ")
            brute_force(cipher)

        elif choice == '4':
            print("\n── ANALISIS FREKUENSI ──")
            text = input("  Masukkan teks : ")
            freq = frequency_analysis(text)
            print("\n  Distribusi Frekuensi Karakter:")
            for ch, count in freq.items():
                bar = "█" * count
                print(f"    {ch}: {bar} ({count})")

        elif choice == '5':
            print("\n── VERIFIKASI BIJEKTIF ──")
            pesan = input("  Masukkan plaintext : ")
            k     = get_shift_input()
            ok    = verify_bijection(pesan, k)
            cipher = encrypt(pesan, k)
            back   = decrypt(cipher, k)
            print(f"\n  p              = '{pesan}'")
            print(f"  encrypt(p, {k}) = '{cipher}'")
            print(f"  decrypt(c, {k}) = '{back}'")
            print(f"  f⁻¹(f(p)) = p  : {'✓ TERBUKTI BIJEKTIF' if ok else '✗ GAGAL'}")

        elif choice == '6':
            demo_mode()

        elif choice == '0':
            print("\n  Terima kasih! Program selesai.\n")
            break

        else:
            print("  ⚠  Pilihan tidak valid!")

        input("\n  Tekan Enter untuk lanjut...")


# Entry point — Bab 4: titik awal eksekusi program
if __name__ == "__main__":
    main()
