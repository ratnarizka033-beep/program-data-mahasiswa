# Program Data Mahasiswa

data_mahasiswa = []

def tambah_data():
    nama = input("Masukkan nama mahasiswa: ")
    nim = input("Masukkan NIM: ")
    jurusan = input("Masukkan jurusan: ")
    nilai = float(input("Masukkan nilai: "))
    
    mahasiswa = {
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan,
        "nilai": nilai
    }
    
    data_mahasiswa.append(mahasiswa)
    print("Data berhasil ditambahkan!\n")

def tampilkan_data():
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.\n")
        return
    print("\n=== Daftar Data Mahasiswa ===")
    for i, mhs in enumerate(data_mahasiswa, start=1):
        print(f"{i}. Nama: {mhs['nama']}, NIM: {mhs['nim']}, Jurusan: {mhs['jurusan']}, Nilai: {mhs['nilai']}")
    print()

def hitung_rata_rata():
    if not data_mahasiswa:
        print("Belum ada data untuk dihitung.\n")
        return
    total = sum(mhs["nilai"] for mhs in data_mahasiswa)
    rata = total / len(data_mahasiswa)
    print(f"Rata-rata nilai mahasiswa: {rata:.2f}\n")

while True:
    print("=== MENU DATA MAHASISWA ===")
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Data Mahasiswa")
    print("3. Hitung Rata-Rata Nilai")
    print("4. Keluar")

    pilihan = input("Pilih menu (1/2/3/4): ")

    if pilihan == '1':
        tambah_data()
    elif pilihan == '2':
        tampilkan_data()
    elif pilihan == '3':
        hitung_rata_rata()
    elif pilihan == '4':
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!\n")
