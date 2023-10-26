## Objectives
* Memahami struktur Data _Tuple_
* Memahami cara mengakses anggota _Tuple_
* Deklaarasi _Tuple_
* iterasi _Tuple_  dengan `for`

## Apa it Tuple ?

_Tuple_ dalam Python adalah stuktur data yang digunakan untuk menyimpan sekumpulan data. Tuple bersifat immutable, artinya isi _Tuple_ tidak bisa kita ubah dan hapus. Namun, dapat kita isi dengan berbagai macam nilai dan objek.

## Cara Membuat _Tuple_ di Python
_Tuple_ biasanya dibuat dengan tanda kurung seperti ini:
```{.py}
t = (1234, 4321, 'Hello')

#atau bisa juga tanpa tanda kurung:

t = 1234, 432, 'World!'
#Kedua-duanya valid.
```
## Membuat Tuple Kosong dan Singleton
```{.py}
# Membuat _Tuple_ kosong
kosong = ()
```
Lalu untuk membuat _Tuple_ yang hanya berisi satu (singleton), maka kita harus manambahkan tanda koma di belakangnnya.

Contoh:
```{.py}
# membuat Tuple
satu = ('Isinya',)
siji = "isinya siji",
```
Kenapa harus ditambahkan koma?

Karena kalau tidak ditambahkan koma, akan dianggap sebagai string.
```{.py}
satu = ('isinya') # <-- ini string
siji = "isinya satu" # <-- ini juga string
```
## Mengakses Nilai Tuple
Sama seperti list, _Tuple_ juga memiliki indeks untuk Mengakses item di dalamnya. Indeks _Tuple_ dan list selalu dimulai dari nol 0.

Contoh:
```{.py}`
# membuat _Tuple_
nama = ('unwaha', 'jaya', '2023')

# mengakses nilai _Tuple_
print(nama[1])
Maka hasilnya:
```
Mengkses nilai _Tuple_
Apabila kita coba mengubah nilainya, maka akan terjadi error.

Error mengubah nilai _Tuple_
Ini karena _Tuple_ bersifat immutable.

## Memotong Tuple
Sama seperti _list_, di _Tuple_ juga kita bisa melakukan slicing.

Contoh:
```{.py}
# mula-mula kita punya Tuple seperti ini
web = (123, 'abyasa', 'https://www.abyasa.my.id')

# lalu kita ingin potong agar ditampilkan
# dari indeks nomer 1 sampai 2
print(web[1:2]) #('abyas',)
```
Logikanya sama seperti di list.

## Mengambil Panjang Tuple
Untuk mengambil panjang atau jumlah item di dalam _Tuple_, kita bisa menggunakan fungsi len().

Contoh:
```{.py}
# Membuat Tuple
hari = ('Senin', 'Selasa', 'Rabu', 'Kamis', 'Jum\'at', 'Sabtu', 'Minggu')

# Mengambil panjang _Tuple_ hari
print("Jumlah hari: %d" % len(hari))
```
## Tuple Nested
_Tuple_ juga bisa nested, artinya _Tuple_ bisa diisi dengan _Tuple_.

Contoh:
```{.py}
tuple_1 = "aku", "cinta", "kamu"
tuple_2 = "selama", 3, "tahun"
tuple_3 = (tuple_1, tuple_2) # <- nested tuple_
```
Tuple_3 akan berisi nilai dari Tuple_1 dan Tuple_2.

_Tuple_ juga bisa diisi dengan objek apapun seperti list, dictionary, object, dan lain-lain.

Contoh:

t = ([1,2,3], {'nama': 'abyasa', 'rank': 123}, True)
_Tuple_ t berisi list, dictionary, dan nilai boolean.

## Sequence Unpacking
Proses pembuatan Tuble bisa kita sebut sebagai packing, sementara untuk mengambil (ekstrak) seluruh isinya disebut unpacking.

Contoh:
```{.py}
# mula-mula kita buat _Tuple_ seperti ini
web = 123, "abyasa", "https://www.abyasa.my.id"

# lalu di-unpacking
id_web, nama, url = web

# maka sekarang tiga variabel tersebut akan bernilai
# sesuai yang ada di dalam _Tuple_
#
# mari kita cetak
print(id_web)
print(nama)
print(url)
```
Hasilnya:

Unpacking _Tuple_
Dengan melakukan upacking, isi _Tuple_ akan di-copy ke variabel. Lalu dengan variabel kita bisa melakukan apapun, seperti mengubah isinya. Karena variabel bersifat mutable
