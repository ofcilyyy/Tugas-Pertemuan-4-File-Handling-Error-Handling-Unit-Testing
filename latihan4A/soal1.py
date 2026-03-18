from pathlib import Path

nama = input("Masukkan nama Anda: ")

path = Path("guest.txt")
path.write_text(nama)

print("Nama berhasil disimpan ke file.")