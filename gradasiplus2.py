import datetime
import os

# Data Sementara
setoran_sampah = []
dana_terkumpul = 0
distribusi_dana = []

# Daftar jenis sampah dan harga per kg
jenis_sampah = {
    1: ("Plastik", 2000),
    2: ("Kertas", 1500),
    3: ("Logam", 3000),
    4: ("Kaca", 1000),
    5: ("Elektronik kecil", 5000)
}

# Fungsi header agar tampilan menarik
def header():
    os.system("cls" if os.name == "nt" else "clear")
    print("="*60)
    print("🌿  APLIKASI GRADASI+ - GERAKAN SEDEKAH SAMPAH INDONESIA  🌿".center(60))
    print("="*60)
    print(f"Tanggal: {datetime.date.today()} | Waktu: {datetime.datetime.now().strftime('%H:%M:%S')}".center(60))
    print("="*60)

# Fungsi tampil menu utama
def tampil_menu():
    header()
    print("SMA NEGERI 1 BULULAWANG".center(60))
    print("-"*60)
    print("1. Tambah Setoran Sampah")
    print("2. Lihat Data Setoran")
    print("3. Lihat Total Dana Terkumpul")
    print("4. Distribusi Dana")
    
    print("5. Lihat Riwayat Distribusi")
    print("6. Leaderboard Kelas")
    print("7. Cetak Laporan ke File TXT")
    print("8. Tentang Program")
    print("9. Keluar")
    print("-"*60)

# Fungsi tambah setoran sampah
def tambah_setoran():
    global dana_terkumpul

    header()
    print("🟢 TAMBAH SETORAN SAMPAH")
    print("-"*60)

    kelas = input("Masukkan nama kelas penyetor (contoh: X-1, XI-4): ")

    print("\nPilih jenis sampah:")
    for no, (jenis, harga) in jenis_sampah.items():
        print(f"{no}. {jenis} (Rp {harga}/kg)")

    try:
        pilihan = int(input("\nMasukkan nomor jenis sampah: "))
        if pilihan not in jenis_sampah:
            print("❌ Jenis sampah tidak valid.")
            input("Tekan ENTER untuk kembali...")
            return
    except ValueError:
        print("❌ Input harus berupa angka.")
        input("Tekan ENTER untuk kembali...")
        return

    berat = float(input("Masukkan berat (kg): "))
    jenis, harga = jenis_sampah[pilihan]
    total = berat * harga

    # Simpan data
    setoran_sampah.append({
        "kelas": kelas,
        "jenis": jenis,
        "berat": berat,
        "total": total,
        "tanggal": datetime.date.today()
    })

    dana_terkumpul += total
    print(f"\n✅ Setoran berhasil! Nilai setoran: Rp {total:,.0f}")
    input("Tekan ENTER untuk kembali ke menu...")

# Fungsi lihat data setoran
def lihat_data_setoran():
    header()
    print("📋 DATA SETORAN SAMPAH")
    print("-"*60)

    if not setoran_sampah:
        print("Belum ada data setoran.")
    else:
        for i, data in enumerate(setoran_sampah, start=1):
            print(f"{i}. Kelas {data['kelas']} - {data['jenis']} - {data['berat']} kg - Rp {data['total']:,.0f}")

    input("\nTekan ENTER untuk kembali ke menu...")

# Fungsi total dana
def total_dana():
    header()
    print("💰 TOTAL DANA TERKUMPUL")
    print("-"*60)
    print(f"Total dana saat ini: Rp {dana_terkumpul:,.0f}")
    input("\nTekan ENTER untuk kembali ke menu...")

# Fungsi distribusi dana
def distribusi():
    global dana_terkumpul
    header()
    print("🏦 DISTRIBUSI DANA")
    print("-"*60)
    print(f"Total dana tersedia: Rp {dana_terkumpul:,.0f}\n")

    print("Pilih jenis kegiatan untuk distribusi:")
    print("1. Dana Sosial (bantuan siswa, sedekah, dll)")
    print("2. Dana Keagamaan (kegiatan rohani, bakti sosial, dll)")
    print("3. Kembali ke Menu Utama")

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        kegiatan = "Dana Sosial"
    elif pilihan == "2":
        kegiatan = "Dana Keagamaan"
    else:
        return

    jumlah = float(input(f"Masukkan jumlah dana untuk {kegiatan}: Rp "))
    if jumlah > dana_terkumpul:
        print("❌ Dana tidak mencukupi.")
        input("Tekan ENTER untuk kembali...")
        return

    dana_terkumpul -= jumlah
    distribusi_dana.append({
        "kegiatan": kegiatan,
        "jumlah": jumlah,
        "tanggal": datetime.date.today()
    })

    print(f"\n✅ Dana Rp {jumlah:,.0f} disalurkan untuk {kegiatan}.")
    input("Tekan ENTER untuk kembali...")

# Fungsi riwayat distribusi
def riwayat():
    header()
    print("📜 RIWAYAT DISTRIBUSI DANA")
    print("-"*60)
    if not distribusi_dana:
        print("Belum ada distribusi dana.")
    else:
        for i, d in enumerate(distribusi_dana, start=1):
            print(f"{i}. {d['tanggal']} - {d['kegiatan']} - Rp {d['jumlah']:,.0f}")
    input("\nTekan ENTER untuk kembali...")

# ============================
# ⚡ FITUR BARU: LEADERBOARD
# ============================
def leaderboard():
    header()
    print("🏆 LEADERBOARD KELAS 🏆")
    print("-"*60)

    if not setoran_sampah:
        print("Belum ada data setoran.")
        input("ENTER untuk kembali...")
        return

    # Hitung total dana per kelas
    ranking = {}
    for s in setoran_sampah:
        kelas = s["kelas"]
        ranking[kelas] = ranking.get(kelas, 0) + s["total"]

    # Urutkan
    ranking_sorted = sorted(ranking.items(), key=lambda x: x[1], reverse=True)

    print("10 Kelas Terbaik:")
    print("-"*60)
    for i, (kelas, total) in enumerate(ranking_sorted[:10], start=1):
        print(f"{i}. {kelas} - Rp {total:,.0f}")

    input("\nTekan ENTER untuk kembali...")

# ============================
# ⚡ FITUR BARU: CETAK LAPORAN
# ============================
def cetak_laporan():
    header()
    print("📝 MEMBUAT LAPORAN KE FILE TXT")
    print("-"*60)

    filename = "laporan_gradasi.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("LAPORAN PROGRAM GRADASI\n")
        f.write("="*50 + "\n")
        f.write(f"Tanggal pembuatan: {datetime.date.today()}\n\n")

        # Total dana
        f.write("TOTAL DANA TERKUMPUL:\n")
        f.write(f"Rp {dana_terkumpul:,.0f}\n\n")

        # Leaderboard
        f.write("LEADERBOARD KELAS:\n")
        ranking = {}
        for s in setoran_sampah:
            kelas = s["kelas"]
            ranking[kelas] = ranking.get(kelas, 0) + s["total"]
        ranking_sorted = sorted(ranking.items(), key=lambda x: x[1], reverse=True)

        for i, (kelas, total) in enumerate(ranking_sorted[:10], start=1):
            f.write(f"{i}. {kelas} - Rp {total:,.0f}\n")
        f.write("\n")

        # Riwayat Distribusi
        f.write("RIWAYAT DISTRIBUSI DANA:\n")
        if not distribusi_dana:
            f.write("Belum ada distribusi dana.\n")
        else:
            for d in distribusi_dana:
                f.write(f"{d['tanggal']} - {d['kegiatan']} - Rp {d['jumlah']:,.0f}\n")

    print(f"✅ Laporan berhasil dibuat: {filename}")
    input("Tekan ENTER untuk kembali...")

# Tentang program
def tentang():
    header()
    print("ℹ️  TENTANG PROGRAM GRADASI")
    print("-"*60)
    print("Program GRADASI adalah gerakan siswa untuk mengumpulkan sampah")
    print("yang dikonversi menjadi dana kebaikan seperti kegiatan sosial dan keagamaan.")
    input("\nTekan ENTER untuk kembali ke menu...")

# Program utama
def main():
    while True:
        tampil_menu()
        pilihan = input("Pilih menu (1-9): ")

        if pilihan == "1":
            tambah_setoran()
        elif pilihan == "2":
            lihat_data_setoran()
        elif pilihan == "3":
            total_dana()
        elif pilihan == "4":
            distribusi()
        elif pilihan == "5":
            riwayat()
        elif pilihan == "6":
            leaderboard()
        elif pilihan == "7":
            cetak_laporan()
        elif pilihan == "8":
            tentang()
        elif pilihan == "9":
            header()
            print("Terima kasih telah menggunakan Aplikasi GRADASI! 🌱")
            break
        else:
            print("Pilihan tidak valid.")
            input("Tekan ENTER untuk ulang...")

if __name__ == "__main__":
    main()

