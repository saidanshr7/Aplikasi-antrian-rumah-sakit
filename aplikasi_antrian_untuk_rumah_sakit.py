from collections import deque
import getpass

class SistemAntreanRumahSakit:
    def __init__(self):
        self.antrean = deque()
        self.nomor_terakhir = 0

    def ambil_nomor(self, nama_pasien):
        self.nomor_terakhir += 1
        nomor = self.nomor_terakhir

        self.antrean.append({
            "nomor": nomor,
            "nama": nama_pasien
        })

        print(f"\nNomor Antrean: A{nomor:03d}")
        print(f"Nama Pasien  : {nama_pasien}")

    def panggil_pasien(self):
        if not self.antrean:
            print("\nTidak ada antrean.")
            return

        pasien = self.antrean.popleft()

        print("\n=== PASIEN DIPANGGIL ===")
        print(f"Nomor : A{pasien['nomor']:03d}")
        print(f"Nama  : {pasien['nama']}")

    def tampilkan_antrean(self):
        if not self.antrean:
            print("\nAntrean kosong.")
            return

        print("\n=== DAFTAR ANTREAN ===")
        for pasien in self.antrean:
            print(f"A{pasien['nomor']:03d} - {pasien['nama']}")

    def jumlah_antrean(self):
        print(f"\nJumlah pasien menunggu: {len(self.antrean)}")


# Data login admin
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def login_admin():
    print("===== LOGIN ADMIN =====")

    username = input("Username: ")
    password = getpass.getpass("Password: ")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("\nLogin berhasil!")
        return True
    else:
        print("\nUsername atau password salah!")
        return False


def menu_admin():
    sistem = SistemAntreanRumahSakit()

    while True:
        print("\n===== SISTEM ANTREAN RUMAH SAKIT =====")
        print("1. Tambah Pasien")
        print("2. Panggil Pasien")
        print("3. Lihat Antrean")
        print("4. Jumlah Antrean")
        print("5. Logout")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama = input("Nama pasien: ")
            sistem.ambil_nomor(nama)

        elif pilihan == "2":
            sistem.panggil_pasien()

        elif pilihan == "3":
            sistem.tampilkan_antrean()

        elif pilihan == "4":
            sistem.jumlah_antrean()

        elif pilihan == "5":
            print("Logout berhasil.")
            break

        else:
            print("Menu tidak tersedia.")


def main():
    if login_admin():
        menu_admin()


if __name__ == "__main__":
    main()

def panggil_suara(nomor):
    pesan = (
        f"Perhatian. Nomor antrean A {nomor:03d}. "
        f"Silakan menuju loket pendaftaran. Terima kasih."
    )

    engine.say(pesan)
    engine.runAndWait()