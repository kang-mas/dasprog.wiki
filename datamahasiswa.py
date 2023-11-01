#filename : datamahasiswa.py

import os

mahasiswa={
    "1234567":{
        "nim":1234567,
        "nama":"mahesa",
        "prodi" : "Pendidikan  Fisika",
        "tahun" : 2045
    },
}

while True:
	print("======PROGRAM DATA MAHASISWA======")
	print("1. Tampilkan Data Mahasiswa")
	print("4. Keluar")
	print("==================================")

	pilihan=input("Masukkaan Pilihan :")

	if pilihan =="1":
		nim=input("masukkan NIM :")
		mhs=mahasiswa[nim]
		os.system('cls')
		print("======DATA MAHASISWA======")
		print("s")
			
