from pathlib import Path

print("Masukkan nama tamu (ketik 'q' untuk berhenti)")

while True:
    nama = input("Masukkan nama anda: ")
    if nama.lower() == "q":
        break
    with open("guest.book.txt", "a") as file:
        file.write(nama + "\n")

print("Semua nama telah disimpan ke guest.book.txt")