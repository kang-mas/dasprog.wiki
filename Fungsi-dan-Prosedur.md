
Pada pembuatan program yang kompleks dan memiliki banyak fitur, disarankan menggunakan __Fungsi__.

karena Bisa jadi kita akan kerepotan menulis kode programnya, karena banyak yang harus ditulis dan kode akan menjadi sulit dibaca dan dirawat (_maintenance_).

Dengan __fungsi__, kita dapat memecah program besar menjadi sub program yang lebih sederhana.

Masing-masing fitur pada program dapat kita buat dalam satu __fungsi__.

Pada saat kita membutuhkan fitur tersebut, kita tinggal panggil fungsinya saja.

## Cara Membuat Fungsi pada Python
__Fungsi__ pada Python, dibuat dengan kata kunci `def` kemudian diikuti dengan nama fungsinya.

Contoh:
```{.py}
def nama_fungsi():
    print "Hello ini Fungsi"
```

Setelah __fungsi__ dibuat, kita bisa memanggilnya seperti ini:

`nama_fungsi()`

Sebagai contoh, coba tulis kode program berikut:
```{.py}
# Membuat Fungsi
def salam():
    print "Hello, Selamat Pagi"

## Pemanggilan Fungsi
salam()

'''
Hasilnya:

Hello, Selamat Pagi
Coba panggil sebanyak 3x:
'''

# Membuat Fungsi
def salam():
    print "Hello, Selamat Pagi"

## Pemanggilan Fungsi
salam()
salam()
salam()
'''
Hasilnya:

Hello, Selamat Pagi
Hello, Selamat Pagi
Hello, Selamat Pagi
'''
```

__fungsi__ juga dapat dipanggil pada __fungsi__ lain, bahkan bisa memanggil dirinya sendiri. __Fungsi__ yang memanggil dirinya sendiri, disebut fungsi rekursif.

## Fungsi dengan Parameter
Parameter adalah variabel yang menampung nilai untuk diproses di dalam fungsi.
Fungsi dengan parameter
Contoh:
```{.py}
def salam(ucapan):
    print(ucapan)

```
Pada contoh diatas, kita membuat fungsi dengan parameter ucapan.

Cara memanggil fungsi yang memiliki parameter adalah seperti ini:

`salam("Selamat siang")`

`"Selamat siang"` adalah nilai parameter yang kita berikan.

jika parameter lebih dari satu, Kita bisa menggunakan tanda koma (,) untuk memisahnya.

Contoh:

```{.py}
# Membuat fungsi dengan parameter
def luas_segitiga(alas, tinggi):
    luas = (alas * tinggi) / 2
    print ("Luas segitiga: %f" % luas);

# Pemanggilan fungsi
luas_segitiga(4, 6) #Luas segitiga: 12.000000
```
## Fungsi yang Mengembalikan Nilai
Fungsi yang tidak mengembalikan nilai biasanya disebut dengan prosedur.

Namun, kadang kita butuh hasil proses dari fungsi untuk digunakan pada proses berikutnya.

Maka fungsi harus mengembalikan nilai dari hasil pemrosesannya.

Cara mengembalikan nilai adalah menggunakan kata kunci `return` lalu diikuti dengan nilai atau variabel yang akan dikembalikan.

Fungsi retrun python
Contoh:
```{.py}
def luas_persegi(sisi):
    luas = sisi * sisi
    return luas

# pemanggilan fungsi
print ("Luas persegi: %d" % luas_persegi(6)) #Luas persegi: 36
```
Apa bedanya dengan fungsi `luas_segitiga()` yang tadi?

Pada fungsi `luas_segitiga()` kita melakukan print dari hasil pemrosesan secara langsung di dalam fungsinya.

Sedangkan fungsi `luas_persegi()`, kita melakukan print pada saat pemanggilannya.

Jadi, fungsi `luas_persegi()` akan bernilai sesuai dengan hasil yang dikembalikan.

Sehingga kita dapat memanfaatkannya untuk pemerosesan berikutnya.

Misalnya seperti ini:
```{.py}
# rumus: sisi x sisi
def luas_persegi(sisi):
    luas = sisi * sisi
    return luas


# rumus: sisi x sisi x sisi
def volume_persegi(sisi):
    volume = luas_persegi(sisi) * sisi
```
Pada contoh di atas, kita melakukan pemanggilan fungsi `luas_persegi()` untuk menghitung volume persegi.

## Variabel Global dan Lokal pada Python
Variabel Global adalah variabel yang bisa diakses dari semua fungsi, sedangkan variabel lokal hanya bisa diakses di dalam fungsi tempat ia berada saja.

Pada Python, urutan pengaksesan variabel (scope) dikenal dengan sebutan LGB (Local, Global, dan Build-in).

Jadi program python mulai mencari vairabel lokal terlebih dahulu, kalau ada maka itu yang digunakan.

Tapi kalau tidak ada, pencarian terus ke Global, dan Built-in.

Variabel Built-in adalah variabel yang sudah ada di dalam Python.

Contoh program:

```{.py}
# membuat variabel global
nama = "abyasa"
versi = "1.0.0"

def help():
    # ini variabel lokal
    nama = "Programku"
    versi = "1.0.2"
    # mengakses variabel lokal
    print ("Nama: %s" % nama)
    print ("Versi: %s" % versi)


# mengakses variabel global
print ("Nama: %s" % nama)
print ("Versi: %s" % versi)

# memanggil fungsi help()
help()
'''
Hasilnya:

Nama: abyasa
Versi: 1.0.0
Nama: Programku
Versi: 1.0.2
'''
```
Perhatikanlah variabel nama yang berada di dalam fungsi `help()` dan diluar fungsi `help()`.

Variabel nama yang berada di dalam fungsi `help()` adalah variabel lokal.

Jadi, saat kita memanggil fungsi `help()` maka nilai yang akan tampil adalah nilai yang ada di dalam fungsi `help()`.

Kenapa tidak tampil yang global?

Karena itu tadi…

Python mulai mencari dari lokal, ke global, dan built-in.

Kalau di tiga tempat itu tidak ditemukan, maka biasanya akan terjadi NameError atau variabel tidak ditemukan.

## Contoh Program dengan Fungsi
Biaklah, sekarang tiba saatnya kita membuat program…

Silahkan buat file baru bernama program_fungsi.py.

Lalu kita mulai tulis kodenya.

Pertama kita buat sebuah variabel global berupa list untuk menampung judul-judul buku.
```{.py}
# Variabel global untuk menyimpan data Buku
buku = []
```
Nanti program ini akan mampu melakukan operasi CRUD (Create, Read, Update, dan Delete). Maka kita membutuhkan fungsi-fungsi berikut:

`show_data()` untuk menampilkan data dari list buku;
`insert_data()` untuk menambahkan data ke list buku;
`edit_data()` untuk mengedit data di list buku;
`delete_data()` untuk untuk menghapus data dari list buku.
Mari kita buat semuanya.

Dimulai dari fungsi `show_data()`:
```{.py}
# fungsi untuk menampilkan semua data
def show_data():
    if len(buku) <= 0:
        print ("BELUM ADA DATA")
    else:
        for indeks in range(len(buku)):
            print ("[%d] %s" % (indeks, buku[indeks]))
```
Fungsi di atas akan mengecek isi dari list buku. Jika isinya kosong `(len(buku) <= 0) ` maka tampilkan `"BELUM ADA DATA"`.

Namun, apabila ada isinya, maka tampilkan semua isinya dengan perulangan.

Selanjutnya membuat fungsi `insert_data()`:
```{.py}
# fungsi untuk menambah data
def insert_data():
    buku_baru = raw_input("Judul Buku: ")
    buku.append(buku_baru)
```
Fungsi di atas akan mengambil input dari user kemudian diisi ke dalam list buku dengan fungsi `append()`.

Fungsi `append()` adalah fungsi untuk menambahkan item di akhir _list_.

Selain `append()` ada juga `prepend()`. Namun, untuk kasus ini, kita pakai `append()` saja.

Selanjutnya membuat fungsi `edit_data()`:
```{.py}
# fungsi untuk edit data
def edit_data():
    show_data()
    indeks = input("Inputkan ID buku: ")
    if(indeks > len(buku)):
        print "ID salah"
    else:
        judul_baru = raw_input("Judul baru: ")
        buku[indeks] = judul_baru
```
Fungsi di atas akan menampilkan isi dari list buku dengan memanggil fungsi `show_data()` di dalamnya.

Setelah itu, kita meminta user untuk menginputkan ID atau nomer indeks buku yang akan diedit.

Lalu kita lakukan pengecekan, jika ID yang diinputkan melebihi dari isi list buku `(indeks > len(buku))`, maka tampilkan pesan "ID salah".

Namun, apabila tidak melebihi dari isi buku, maka ambil input untuk judul baru dan simpan sesuai ID-nya.

Selanjutnya membuat fungsi `delete_data()`:
```{.py}
# fungsi untuk menhapus data
def delete_data():
    show_data()
    indeks = input("Inputkan ID buku: ")
    if(indeks > len(buku)):
        print "ID salah"
    else:
        buku.remove(buku[indeks])

```
Hampir sama dengan fungsi `edit_data()`. Fungsi `delete_data()` juga harus menampilkan isi list buku dan mengambil ID yang akan dihapus.

Kita dapat menghapus item pada list dengan fungsi `remove()`.

Apakah sudah selesai?

Belum, masih ada dua fungsi lagi yang kita butuhkan:

Fungsi untuk menampilkan menu
Fungsi untuk keluar (sudah ada di python: exit())
Ok, mari kita buat:
```{.py}
# fungsi untuk menampilkan menu
def show_menu():
    print "\n"
    print "----------- MENU ----------"
    print "[1] Show Data"
    print "[2] Insert Data"
    print "[3] Edit Data"
    print "[4] Delete Data"
    print "[5] Exit"
    
    menu = input("PILIH MENU> ")
    print "\n"

    if menu == 1:
        show_data()
    elif menu == 2:
        insert_data()
    elif menu == 3:
        edit_data()
    elif menu == 4:
        delete_data()
    elif menu == 5:
        exit()
    else:
        print "Salah pilih!"
```
Fungsi di atas akan menampilkan menu dari 1–5, lalu memanggil fungsi-fungsi yang sudah dibuat berdasarkan menu yang dipilih.

Terakhir, kita harus membuat main loop programnya.
```{.py}
if __name__ == "__main__":

    while(True):
        show_menu()
```
Program akan mengulang terus-menerus sampai fungsi exit() dieksekusi.

`if __name__ == "__main__":` adalah blok main di Python. Sebenarnya tanpa ini, programnya sudah bisa dijalankan.

Tapi biar cakep, kita tambahkan saja.

Sehingga kode lengkapnya akan seperti ini:
```{.py}
# Variabel global untuk menyimpan data Buku
buku = []


# fungsi untuk menampilkan semua data
def show_data():
    if len(buku) <= 0:
        print "BELUM ADA DATA"
    else:
        for indeks in range(len(buku)):
            print "[%d] %s" % (indeks, buku[indeks])


# fungsi untuk menambah data
def insert_data():
    buku_baru = raw_input("Judul Buku: ")
    buku.append(buku_baru)

# fungsi untuk edit data
def edit_data():
    show_data()
    indeks = input("Inputkan ID buku: ")
    if(indeks > len(buku)):
        print "ID salah"
    else:
        judul_baru = raw_input("Judul baru: ")
        buku[indeks] = judul_baru

# fungsi untuk menhapus data
def delete_data():
    show_data()
    indeks = input("Inputkan ID buku: ")
    if(indeks > len(buku)):
        print "ID salah"
    else:
        buku.remove(buku[indeks])

# fungsi untuk menampilkan menu
def show_menu():
    print "\n"
    print "----------- MENU ----------"
    print "[1] Show Data"
    print "[2] Insert Data"
    print "[3] Edit Data"
    print "[4] Delete Data"
    print "[5] Exit"
    
    menu = input("PILIH MENU> ")
    print "\n"

    if menu == 1:
        show_data()
    elif menu == 2:
        insert_data()
    elif menu == 3:
        edit_data()
    elif menu == 4:
        delete_data()
    elif menu == 5:
        exit()
    else:
        print "Salah pilih!"


if __name__ == "__main__":

    while(True):
        show_menu()
```
Cobalah untuk mengeksekusinya dan perhatikan hasilnya.

## Fungsi lambda (lambda expression)

_Lambda expression_ di Python adalah sebuah ekspresi untuk membuat fungsi.

_Lambda_ sendiri berasal dari teori kalkulus, yakni Lambda Calculus yang dikenalkan oleh Alonzo Church di tahun 1930.

Berkat _lambda_, kita bisa membuat fungsi tanpa nama atau dikenal juga dengan anonymous function.

Misalkan kita punya fungsi penjumlahan kuadrat seperti ini:
```{.py}
def suqare_sum(x,y):
  return x**2 + y**2
```
Nah, dengan lambda.. kita tidak perlu menggunakan def dan return, bahkan kita juga tidak perlu menuliskan namanya.

`lambda x,y : x**2 + y**2`


### Fungsi lambda di Python
Lambda bisa memiliki lebih dari satu argumen atau parameter, tapi hanya bisa memiliki satu ekspresi atau isi.

Contoh:

`greeting = lambda name: print(f"Hello, {name}")` 
Karena fungsi lambda tidak punya nama, jadi kita butuh variabel untuk menyimpannya.

Nanti saat kita mau panggil, kita tinggal tuliskan saja nama variabelnya seperti ini:

greeting("Mahesa")
greeting("Dian")
greeting("Ayu")


## Anonymous Function di Python
Karena lambda adalah anonymous function, ia akan bebas menggunakan nama apa saja.

Dengan kata lain, fungsi lambda bisa disimpan di variabel mana pun.

Ini tentunya tidak bisa dilakukan oleh fungsi yang dibuat dengan def.

Coba perhatikan ini:

### fungsi anonymous di Python
Saya mencoba membuat fungsi say_hello() dengan def, kemudian menyimpannya ke dalam variabel ucapin.

Tapi malah error!

Ini karena fungsi tersebut bukanlah fungsi anonymous yang boleh dibah-ubah namanya.

Lalu coba perhatikan di baris terakhir, fungsi lambda greeting() yang sudah dibuat disimpan lagi ke variabel yang berbeda, yakni sapa.
```
greeting = lambda name: print(f"Hello, {name}")
sapa = greeting
greeting("Andi")
sapa("Neli")
```
Hasilnya nggak akan error, karena ini adalah fungsi anonymous atau lambda.


### Eksekusi Lambda Secara Langsung
Kelebihan fungsi lambda dibandingkan def adalah bisa kita eksekusi langsung.


Contohnya:

`(lambda x,y: x**2 + y**2)(4,6)`
Tanda kurung yang mengapit fungsi lambda artinya kita akan langsung mengeksekusi fungsi tersebut.

Lalu kurung berikutnya akan berisi parameter.

Angka 4 dan 6 adalah parameter x dan y yang akan diberikan kepada fungsi lambda.

Mak akita akan langsung mendapatkan hasilnya, yakni: 4**2 + 6**2 = 52.

Hasil dari eksekusi ini bisa juga kita simpan ke dalam variabel.

`hasil = (lambda x,y: x**2 + y**2)(4,6)`
### Mengapa Harus Pakai Lambda?
Kita memang tidak harus selalu menggunakan Lambda, tapi dalam kasus tertentu lambda lebih baik dibandingkan fungsi biasa.

Lambda biasanya dibutuhkan saat kita ingin membuat fungsi dalam satu baris.

Biasanya saat menggunakan fungsi-fungsi seperti filter(), map(), dan reduce() kita akan membutuhkan lambda.

Mengapa?

Karena di fungsi-fungsi tersebut membutuhkan parameter fungsi.

Contoh:
```
bilangan = [10,2,8,7,5,4,3,11,0, 1]
filtered_result = map (lambda x: x*x, bilangan) 
print(list(filtered_result))
```
Hasilnya:

`[100, 4, 64, 49, 25, 16, 9, 121, 0, 1]`
Pada fungsi map() kita memberikan parameter dengan fungsi lambda.

Mengapa bisa begitu?

Karena lambda bisa disimpan ke dalam variabel, otmatis dia akan bisa juga jadi parameter.

Satu lagi contoh dengan fungsi `filter()`:
```
>>> # menentukan bilangan genap
>>> genap = lambda x: x%2 == 0
>>> list(filter(genap, range(11)))
[0, 2, 4, 6, 8, 10]
```
Atau bisa dibuat dalam satu baris seperti ini:
```
>>> list(filter(lambda x: x%2 == 0, range(11)))
[0, 2, 4, 6, 8, 10]
```
Jadi mengepa harus pakai Lambda?

Ya karena kita akan membutuhkannya saat menggunakan fungsi tertentu

## Apa Maksud dari \*args dan \*\*kwargs pada Python?

\*args dan  \*\*kwargs sebenarnya adalah sebuah variabel. Kadang juga disebut dengan magic variable, karena kemampuannya yang aneh.

Variabel ini memiliki kemampuan khusus karena ada tanda bintang (\*) di depannya.

Kapan waktu yang tepat menggunakannya?

Apa bedanya \*args dan \*\*kwargs?

Mari kita bahas.


Kapan \*args dan \*\*kwargs digunakan?
Jika kita mencoba membuat variabel dengan nama \*args dan \*\*kwargs, maka akan terjadi error.

Error saat membuat variabel args
Kenapa bisa begitu?

Karena ada simbol bintang (\*) di depannya. Sedangkan pada aturan penulisan variabel di Python, kita tidak dibolehkan menggunakan simbol di depan, kecuali underscore (\_).

Lalu di mana penggunaannya?

Variabel \*args dan \*\*kwargs digunakan sebagai parameter pada fungsi.

Contoh:
```{.py}
# Pembuatan fungsi
def panggil(*nama):
    print "daftar orang yang dipanggil:"
    for orang in nama:
        print orang

# pemanggilan fungsi
panggil("dian", "deni", "agus")
```
Catatan: nama \*args dan \*\*kwargs bukanlah sesuatu yang baku. Kita juga bisa membuatnya sesuka hati seperti \*nama, \*\*nama, \*buku, dsb.
Hasil outputnya:
```
daftar orang yang dipanggil:
dian
deni
agus
```
Pada contoh di atas, kita memberikan tiga paramter ke dalam fungsi panggil().
```
panggil("dian", "deni", "agus")
```
Sedangkan pada pembuatanya kita hanya menggunakan satu parameter, yaitu: \*nama.

Kok bisa?

Inilah ajaibnya.

Saat kita menambahkan tanda bintang (\*) di depan parameter, kita bisa memberikan parameter berapapun yang kita inginkan saat pemanggilan.
```
panggil("dian", "deni", "agus")
panggil("toni", "amir", "dian", "deni", "agus")
panggil("dion", "beni", "heri", "hadi")
```
Jadi, kapan waktu yang tepat menggunakan \*args dan \*\*kwargs?

Waktu yang tepat menggunakan \*args dan \*\*kwargs adalah saat kita membuat fungsi dan jumlah parameternya tidak jelas alias tidak pasti (not fixed).

Biasanya kan kita membuat seperti ini:
```
def colek(nama1, nama2, nama2):
    pass
```
Fungsi tersebut hanya mampu menerima tiga parameter saja.
```
colek("eko", "rian", "dwi")

# coba berikan 1 parameter pasti akan error
colek("anto")
```
Lalu bagaimana kalau ingin lebih dari tiga, kadang juga kita ingin satu saja?

di sanalah kita harus menggunakan \*args dan \*\*kwargs.


###  Apa Perbedaan dari \*args dan \*\*kwargs?
Perbedaan yang paling terlihat adalah dari jumlah tanda bintangnya.

\*args menggunakan satu tanda bintang, sedangkan \*\*kwargs menggunakan dua tanda bintang.

Antara tanda bintang satu dan dua, itu memiliki perbedaan:

\* artinya akan membuat parameter menjadi tuple.
\*\* artinya akan membuat parameter menjadi dictionary.
Antara \*args dan \*\*kwargs, cocoknya dipakai di mana?

Sebenarnya tergantung dari kasusnya.

Saat kita menggunakan \*\*kwargs kita diharuskan membuat keyword atau kata kunci ke dalam parameternya.

Seperti ini:

`panggil(nama="mahesa")`
Untuk lebih jelasnya, silahkan perhatikan contoh program berikut:
```
# membuat fungsi dengan parameter *args
def kirim_sms(*nomer):
    print nomer

# membuat fungsi dengan parameter **kwargs
def tulis_sms(**isi):
    print isi

# Pemanggilan fungsi *args
kirim_sms(123, 888, 4444)

# pemanggilan fungsi **kwargs
tulis_sms(tujuan=123, pesan="apa kabar")
```
Hasil outputnya:
```
(123, 888, 4444)
{'tujuan': 123, 'pesan': 'apa kabar'}
```
Kita juga bisa memanggil fungsinya seperti ini:
```
# siapkan parameternya
list_nomer = [123, 888, 4444]
isi_sms = {'tujuan': 4444, 'pesan': 'mau daftar pak'}

# pemanggilan fungsi
kirim_sms(*list_nomer)
tulis_sms(**isi_sms)
```
Hasil ouutputnya juga akan sama.

### Contoh Kasus di Dunia Nyata
Bagaimana contoh penggunaan \*args dan \*\*kwargs di dunia nyata?

Seperti yang telah kita ketahui, dengan \*args dan \*\*kwargs kita bisa membuat parameter fungsi menjadi dinamis.

Salah satu contoh kasus penerapannya di dunia nyata: Fungsi untuk menghitung nilai rata-rata.

Karena data yang akan kita hitung nilai rata-ratanya bersifat dinamis, maka kita harus menggunakan \*args atau \*\*kwargs.

Contoh programnya:
```
# membuat fungsi rata-rata
def rata_rata(*data):
    banyak_data = len(data)
    jumlah_data = sum(data)
    nilai_rata_rata = float(jumlah_data) / float(banyak_data)
    return nilai_rata_rata

print rata_rata(2,4,1,2,4,1,2,3,4,5,1,8,2)
```
Fungsi `len()` adalah fungsi untuk menghitung banyak data yang terdapat dalam tuple atau list. Sedangkan fungsi `sum()` adalah fungsi untuk menjumlahkan semua data-nya.

Selanjutnya kita terapkan rumus nilai rata-rata:
```
rata_rata = jumlah_data / banyak_data
```
Hasil outputnya:
```
3.0
```

## QUIZ
```{.py}
#filename:quizlistmahasiswa.py
import os
import json

# membuat fungsi menu

def menu():
    print("==Program Data Mahasiswa==")
    print("==========================")
    print("1. Input Data Mahasiswa")
    print("2. Cari Data Mahasiswa")
    print("3. Ubah Data Mahasiswa")
    print("4. Keluar")
    print("==========================")
    ops= input("masukkan pilihan :")

    return ops

# end fungsi menu

#fungsi tambahmahasiswa
def tambahMahasiswa():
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

#end fungsi
#TUGAS
#fungsi editMahasiswa 
def editmahasiswa(nim):

#end

#fungsi hapusMahasiswa
def hapusMahasiswa(nim)
#end

#fungsi cariMahasiswa
def cariMahasiswa(nim):
#end
listmahasiswa={}
if os.path.exists('data.json') :
    f = open('data.json','r')
    listmahasiswa.update(json.load(f))
    print(listmahasiswa)

while True:    
    os.system("cls")
    #menu()

    pilihan = menu()
    
    if pilihan == "1":
        # tambah data dictionary
        # passs
        tambahMahasiswa()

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
            x_quit=input("Tekan enter untuk  kembali ke menu")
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