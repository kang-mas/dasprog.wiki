## Objectives

* Memahami struktur Data _Set_
* Memahami cara mengakses anggota _Set_
* Deklaarasi _Set_
* iterasi _Set_  dengan `for`

## Apa itu Set ?

_Set_ digunakan untuk menyimpan banyaak item data dalam sebuah variable
_Set_ adalah saalah satu dari empat tipe data  yang menyimpan kumpulan data dalam satu variable yang tidak dapat diubah(_unchangable_), diurutkan(_unordered_) dan tidak terindeks (_unindexed_) tapi dapat ditambah dan dihapus


## Cara membuat Set

_Set_ ditulis dengan kurung kurawal, masing-amsing item dipisah dengan koma.

Contoh:
```{.py}
#filename:buatset.py

setBuah={"mangga","pisang","apel"}
print(setBuah)
``` 

item-item daari set idak dapat diubah(_unchangable_), diurutkan(_unordered_), tidak terindeks (_unindexed_) dan unik (_Duplicate value not allowed_)

Contoh:

Contoh:
```{.py}
#ffilename:set2itemsama.py

setBuah={"mangga","pisang","apel","mangga"}
print(setBuah) #{"pisang","apel","mangga"}
``` 

>** Saat _Set_ dibuat maka tidak dapat diedit tapi itemnya dapat ditambah atau dihapus **

## Akses Set per item
item pada Set tidak dapat diakses berdasrkan  indeks (_unindexed_) tapi bisa diakses dengan perulangan `for` atau menanyakaan apaak sebuah nilai yang kita inginkan termasuk anggota _Set_

akses item dengan perulngan `for`
Contoh:

```{.py}
#filename:setwithfor.py

thisset = {"apple", "banana", "cherry"}

for x in thisset:
  print(x)

``` 

cek jika nilai item ada pada _set_
contoh:
```{.py}
#filename:setcekitem.py

thisset = {"apple", "banana", "cherry"}

print("banana" in thisset)

```

## Menambahkan item pada Set

menggunakan metode `add()`untuk menambah satu item pada _set_.

Contoh:

```{.py}
#filename:settambahitem.py

thisset = {"apple", "banana", "cherry"}

thisset.add("orange")

print(thisset)
```


## Menambahkan Set

dengan menggunakan metode `update()` untuk menambahkan dua buah _set_
contoh:
```{.py}
#filename:taambahset.py

thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)

print(thisset)

```  

## Menambahkan Iterable Object

metode `update()` juga bisa digunakan untuk menambahkan _iterable object_(_list_, _tuple_,_dictionary_)

contoh:

```{.py}
#filename:setAddIO.py

thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)

```

## Menghapus Item pada Set

untuk menghapus item pada _set_ gunakan metode `remove()`  dan `discard()`.

Contoh

```{.py}
#filename:setremove.py

thisset = {"apple", "banana", "cherry"}

thisset.remove("banana")

print(thisset)
```

```{.py}
#filename:setdiscard.py

thisset = {"apple", "banana", "cherry"}

thisset.discard("banana")

print(thisset)
```

perbedaan antara metode `remove() ` dan  `discard()` adlah jika item yang akan dihapus tidak ada dalam _set_ maka metode `remove()` akan muncul error.

mmetode `pop()` juga bisa digunakan untuk menghapus item secara random di _set_. metode `pop()` aakkan menghhasilkan item yang dihapus.

Contoh:

```{.py}
#filename:setpop.py

thisset = {"apple", "banana", "cherry"}

x = thisset.pop()

print(x)

print(thisset)
```

## Mengosongkaan Set

metode `clean()` digunakkan untuk menghapus  semua item _set_

Contoh;
```
#filename:setclean.py

thisset = {"apple", "banana", "cherry"}

thisset.clean()

print(thisset)
```

keyword `del` juga bisa digunakan untuk mengosongkaan _set_

contoh:
```
#filename:setdel.py

thisset = {"apple", "banana", "cherry"}

del thisset

print(thisset)
```

##Iterasi Set dengan `for`

```{.py}
#filename:setwithfor.py

thisset = {"apple", "banana", "cherry"}

for x in thisset:
  print(x)

``` 

## Operasi Dua Set

### Menggabungkan dua Set

metode `union()` digunakan untuk menggabbungkan dua set, metode  ini akan menghasilkan _set_ baru.  

ccontoh:
```{.py}
#filename:setunion.py

set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)
```
### mendapatkan item yang sama

metode `intersection_update()`  digunakaan untuk menjaga item yang ada dimasing-masing set.

contoh:
```{.py}
#filename:setintersection_up.py

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

x.intersection_update(y)

print(x) #{"apple"}
``` 

metode `intersection()`  digunakaan untuk membuat set dari item yang ada dimasing-masing set.

contoh:
```{.py}
#filename:setintersection.py

x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

z=x.intersection(y)

print(z)
``` 


### mendapatkan item yang berbeda

metode `symmetric_difference_update()` menjaga item-item yang  ada di kedua _set_ .

Contoh
```{.py}
#filename:setsymmetric_up.py
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

x.symmetric_difference_update(y)

print(x)
```
metode `symmetric_difference()` aakan menghasilkan set baru, degan item-item aang tidak ada dikedua set.

Contoh:
```{.py}
#filename:setsymmetric.py
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

z = x.symmetric_difference(y)

print(z)
```

## Daftar metode Built_in tipe data Set 


|**Method**	|**Description**
|:-------------------------------|:------------------------------------------------------------------------------|
| `add()`	                     | Adds an element to the set                                             |
| `clear()`						 | Removes all the elements from the set                                  |
| `copy()`	                     | Returns a copy of the set |
|`difference()`	                 | Returns a set containing the difference between two or more sets|
|`difference_update()`	         | Removes the items in this set that are also included in another, specified set|
|`discard()`	                 | Remove the specified item|
|`intersection()`	             | Returns a set, that is the intersection of two other sets|
|`intersection_update()`	     | Removes the items in this set that are not present in other, specified set(s)|
|`isdisjoint()`	                 | Returns whether two sets have a intersection or not|
|`issubset()`	                 | Returns whether another set contains this set or not|
|`issuperset()`	                 | Returns whether this set contains another set or not|
|`pop()`	                     | Removes an element from the set|
|`remove()`	                     | Removes the specified element|
|`symmetric_difference()`	     | Returns a set with the symmetric differences of two sets|
| `symmetric_difference_update()`| inserts the symmetric differences from this set and another|
|`union()`	                     | Return a set containing the union of sets|
|`update()`	                     | Update the set with the union of this set and others|

## Perbedaan list, tuple dan set
```
# use of list, tuple, set and 
# dictionary
 
# Lists

l = []
 
# Adding Element into list

l.append(5)

l.append(10)

print("Adding 5 and 10 in list", l)
 
# Popping Elements from list
l.pop()

print("Popped one element from list", l)

print()
 
# Set

s = set()
 
# Adding element into set

s.add(5)

s.add(10)

print("Adding 5 and 10 in set", s)
 
# Removing element from set

s.remove(5)

print("Removing 5 from set", s)

print()
 
# Tuple

t = tuple(l)
 
# Tuples are immutable

print("Tuple", t)

print()
 
# Dictionary

d = {}
 
# Adding the key value pair

d[5] = "Five"

d[10] = "Ten"

print("Dictionary", d)
 
# Removing key-value pair

del d[10]

print("Dictionary", d)

```