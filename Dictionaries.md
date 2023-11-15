## Objective

* Memahami struktur Data _dictionaries_
* Memahami cara mengakses anggota _dictionaries_
* Deklaarasi _dictionaries_
* iterasi _dictionaries_  dengan `for`

## Apa itu  _Dictionaries_ ?

Dictionary adalah stuktur data yang bentuknya pasngan _key_ dan _value_ dan dalam bahasa _php_ biasanya dikenal dengan _associative array_,kata kunci kemudian ada nilaninya. Kata kunci harus unik, sedangkan nilai bisa berupa semua tipe data.

Contoh:
```{.py}
mahasiswa = {
    "nama": "mahesa",
    "NIM" : "12345678"
}
```
Pada contoh di atas kita membuat sebuah _Dictionary_ bernama  `mahasiswa`  dengan isi data `nama` dan `NIM`. `nama` dan `nim` adalah kunci (key) yang akan kita gunakan untuk mengakses nilai di dalamnya.

Inilah perbedaanya dibandingkan _list_ dan _tuple_. _Dictionary_ memiliki kunci berupa teks—bisa juga angka—sedangkan list dan tuple menggunakan indeks berupa angka saja untuk mengakses nilainya.

Dalam bahasa pemrograman lain (seperti PHP), Dictionary juga dikenal dengan sebutan asosiatif array.

## Membuat Dictionary
Hal yang wajib ada di dalam pembuatan Dictionary adalah:

* nama dictionary, key, value,
* _nama dictionary_ berlaku aturan yang sama dengan nama variabel
* _key dictionary_ harus unik
* diapit menggunakan kurung kurawal/curl bracket ({}).
* _key_ dan _value_ dipisah dengan titik dua (:) dan apabila terdapat lebih dari satu item, maka dipisah dengan tanda koma (,).

Contoh satu item:
```{.py}
nama_dict = {
    "key": "value"
}

#Contoh tiga item:

nama_dict = {
    "key1": "value",
    "key2": "value",
    "key3": "value"
}
```

Isi dari Dictionary dapat berupa:

* String
* Integer
* Objek
* List
* Tuple
* Dictionary
* dsb.

Contoh:
```{.py}
mahasiswa={
    "nama":"abyasa",
    "nim":"12345678",
    "umur":22,
    "sosmed":{
        "facebook":"abyasa",
        "x":"@yasa"
    }
}

```

Mari kita lihat isi dari Dictionary di atas:


Contoh:
```{.py}
warna_buah = dict(jeruk="orange", apel="merah", pisang="kuning")

```
Maka akan menghasilkan dictionary seperti ini:
```{.default}
{'jeruk': 'orange', 'pisang': 'kuning', 'apel': 'merah'}
```

## Mengakses Nilai Item dari Dictionary

Kita sudah tahu cara membuat Dictionary, sekarang bagaimana cara mengaksesnya?

Cara mengaksesnya sama seperti list. Namaun kunci yang digunakan bukan angka, melainkan keyword yang sudah kita tentukan di dalam Dictionary-nya.

Contoh:
```{.py}
mahasiswa={
    "nama":"abyasa",
    "nim":"12345678",
    "umur":22,
    "sosmed":{
        "facebook":"abyasa",
        "x":"@yasa"
    }
}

# Mengakses isi dictionary
print("Nama saya adalah %s" % mahasiswa["nama"])
print("Twitter: %s" % mahasiswa["sosmed"]["twitter"])

```
Maka akan menghasilkan:
```{.default}
Nama saya adalah abyasa
Twitter: @yasa
```
Selain dengan cara di atas, kita juga bisa mengambil nilai Dictionary dengan method get().

Contoh:

```{.py}
print(mahasiswa.get("nama")) 
```

Menggunakan Perulangan
Untuk mencetak semua isi Dictionary, kita bisa menggunakan perulangan seperti ini:
```{.py}
# Membuat dictionary
mahasiswa={
    "nama":"abyasa",
    "nim":"12345678",
    "umur":22,
   
}
# Mencetak isi dictionary dengan perulangan
for key in mahasiswa:
    print(mahasiswa[key])
```    
Hasilnya:

??? 

Kita juga bisa melakukannya seperti ini:

```{.py}
for key, val in mahasiswa.items():
    print("%s : %s" % (key, val))
```
Hasilnya:
???


## Mengubah Nilai Item Dictionary
Dictionary bersifat mutable, artinya nilainya dapat kita ubah-ubah. Untuk mengubah nilai Dictionary, kita bisa lakukan seperti ini:

`nama_dic["kunci"] = "Nilai Baru"`

Contoh:
```{.py}
# membuat dictioanary
skill = {
    "utama": "Python",
    "lainnya": ["PHP","Java", "HTML"]
}

# Mencetak isi skill utama
print(skill["utama"])

# mengubah isi skill utama
skill["utama"] = "Rust"

# Mencetak isi skill utama
print(skill["utama"])
```
Maka akan menghasilkan:
```
Python
Rust
```

## Menghapus Item dari Dictionary
Untuk menghapus nilai Dictionary, kita bisa menggunakan perintah del dan method pop().

Method pop() adalah method yang berfungsi untuk mengeluarkan item dari dictionary sedangak fungsi del adalah fungsi untuk menghapus suatu variabel dari memori.

Contoh menghapus dengan del:
```
>>> del skill["utama"]
>>> skill
{'lainnya': ['PHP', 'Java', 'HTML']}
```
Contoh menghapus dengan method pop():
```
>>> skill.pop("utama")
'Rust'
>>> skill
{'lainnya': ['PHP', 'Java', 'HTML']}
```
atau bila kita ingin menghapus semuanya sekaligus, kita bisa menggunakan method clear().

Contoh:

`skill.clear()`

## Menambahkan Item ke Dictionary
Kita bisa menggunakan method update() untuk menambahkan isi ke Dictionary. Parameternya berupa Dictionary.

Selain berfungsi untuk menambahkan, method ini juga berfungsi untuk mengubah nilai dictionary apabila kunci yang dimasukkan sudah ada di dalamnya.

Contoh:

```{.py}
# membuat dictionary user
user = {
    "name": "mahesa"
}

# menambahkan password
user.update({"password": "akucintakamu123"})

print(user)

# update name
user.update({"name": "peternaklinux"})

print(user)
```
Hasilnya:
```
{'name': 'mahesa', 'password': 'akucintakamu123'}
{'name': 'peternaklinux', 'password': 'akucintakamu123'}
```
## Mengambil Panjang Dictionary
Untuk mengambil jumlah data atau panjang Dictionary, kita bisa menggunakan fungsi len().

Contoh:
```
# membuat dictonary
books = {
    "python": "Menguasai Python dalam 2028 jam",
    "java": "Tutorial Belajar untuk Pemula",
    "php": "Membuat aplikasi web dengan PHP"
}

# mencetak jumlah data yang ada di dalam dictionary
print("total buku: %d" % len(books)) #total buku : 3
```

## Review Quiz Konversi Suhu

```{.py}

indeks = {
    "Celcius ": "c",
    "Reamur ": "r",
    "Fahrenheit ": "f",
    "Kelvin ": "k"
}
print("indeks Skala Satuan Suhu")
for i in indeks:
    print("Satuan Suhu :", i, "/t indeks : ", indeks[i])

suhu = float(input("Masukkan Suhu : "))   
satuan = input("Masukkan Indeks Skala Satuan Suhu : ") 

if (satuan == "c"):
    print(suhu, "derajat celcius : ")
    print("Reamur = ", (suhu*4/5),"derajat")
    print("Fahrenheit = ", (suhu*9/5)+32,"derajat")
    print("Kelvin = ", suhu + 273,"derajat")
elif (satuan == "r"):
    print(suhu, "derajat reamur : ")
    print("Celcius = ", (suhu*5/4),"derajat")
    print("Fahrenheit = ", (suhu*9/4)+32,"derajat")
    print("Kelvin = ", (suhu*5/4) + 273,"derajat")
elif (satuan == "f"):
    print(suhu, "derajat fahrenheit : ")
    print("Celcius = ", (5/9)*(suhu-32),"derajat")
    print("Reamur = ", (4/9 * (suhu-32)),"derajat")
    print("Kelvin = ", (5/9)*(suhu-32)+273,"derajat")
elif (satuan == "k"):
    print(suhu, "derajat kelvin : ")
    print("Celcius = ", suhu-273,"derajat")
    print("Reamur = ", (4/5) * (suhu-273),"derajat")
    print("Fahrenheit = ", ((9/5)*(suhu-273) + 32),"derajat")
```

---
##QUIZ
---
```{.py}
#filename:quizlistmahasiswa.py
import os
import json

listmahasiswa={}
if os.path.exists('data.json') :
    f = open('data.json','r')
    listmahasiswa.update(json.load(f))
    print(listmahasiswa)

while True:    
    os.system("cls")
    
    print("==Program Data Mahasiswa==")
    print("==========================")
    print("1. Input Data Mahasiswa")
    print("2. Cari Data Mahasiswa")
    print("3. Ubah Data Mahasiswa")
    print("4. Keluar")
    print("==========================")

    pilihan = input("masukkan pilihan :")
    if pilihan == "1":
        # tambah data dictionary
        # passs
        nim =input("Masukkan NIM [Harus diisi]:")
        nama=input("Masukkan Nama Mahasiswa   :")
        umur=input("Masukkan Umur Mahasiswa   :")
        mahasiswa={}
        mahasiswa.update({"nama":nama})
        mahasiswa.update({"nim":nim})
        mahasiswa.update({"umur":int(umur)})

        #tmbah mahasiswa pada listmahasiswa
        listmahasiswa.update({mahasiswa["nim"]:mahasiswa})
        with open('data.json', 'w') as f:
            json.dump(listmahasiswa,f)

    elif pilihan=="2":
        # cari data berdasrkan nim
        #pass
        nim=input("Masukkan NIM yang dicari [tidak boleh kosong] :")
        if nim in listmahasiswa:
            mahasiswa=listmahasiswa[nim]
            print(mahasiswa)
        else:
            print("NIM tidak ditemukan!")

        while True:
            x_quit=input("")
            if x_quit =="":
                break


    elif pilihan == "3":
        # ubah data berdasarkan nim
        #pass
        nim=input("Masukkan NIM data mahasiswa yang akan diubah :")
        if nim in listmahasiswa:
            mahasiswa=listmahasiswa[nim]
            print(mahasiswa)
            nama=input("Masukkan Nama Mahasiswa   :")
            umur=input("Masukkan Umur Mahasiswa   :")
            if nama != "" :
                mahasiswa.update({"nama": nama})
            if umur != "" :
                mahasiswa.upate({"umur":int(umur)})

            listmahasiswa.update({nim:mahasiswa})
            with open('data.json', 'w') as f:
                json.dump(listmahasiswa,f)
        else:
            print("NIM tidak ditemukan!")
        while True:
            x_quit=input("")
            if x_quit =="":
                break

    elif pilihan=="4":
        break
    else :
        print("pilihan tidak tersedia")
```
