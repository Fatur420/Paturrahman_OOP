# Paturrahman_OOP
# kelas -> motor
# Objek -> surat2, kondisi_mesin, merk, model, harga, cc, warna
# nama : paturrahman
# nim  : 24241154

class Motor:
    def __init__(self, merk, warna, model, cc, kondisi_mesin, surat2, harga):
        self.merk = merk
        self.warna = warna
        self.model = model
        self.cc = cc
        self.kondisi_mesin = kondisi_mesin
        self.surat2 = surat2
        self.harga = harga

    def tampilkan_info(self):
        print("=== DATA MOTOR ===")
        print(f"Merk           : {self.merk}")
        print(f"Warna          : {self.warna}")
        print(f"Model          : {self.model}")
        print(f"CC             : {self.cc}")
        print(f"Kondisi Mesin  : {self.kondisi_mesin}")
        print(f"Surat-surat    : {self.surat2}")
        print(f"Harga          : {self.harga}")

# Membuat objek motor
motor1 = Motor("Vespa", "Silver", "Sprint", 150, "Normal", "Lengkap (STNK, BPKB)", "50 Juta")

# Menampilkan hasil
motor1.tampilkan_info()
