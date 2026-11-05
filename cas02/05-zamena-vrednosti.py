'''
Zadatak: zameniti vrednosti promenljivih niz1 i niz2.
niz1 nakon zamene treba da pokazuje na vrednost "TGCATGCA".
niz2 nakon zamene treba da pokazuje na vrednost "ATCGATCG".
'''
niz1 = "ATCGATCG"

niz2 = "TGCATGCA"

'''
Pogrešan primer:
niz1 = niz2
niz2 = niz1.
Zbog čega?
Na početku memorija izgleda ovako:
---
adresa  vrednost    referenca
0       "ATCGATCG"  niz1
1       "TGCATGCA"  niz2
---
Nakon izvršenog izraza niz1 = niz2,
vrednost iz niz2 ("TGCATGCA") se dodeljuje referenci niz1
pa nakon toga memorija izgleda ovako:
---
adresa  vrednost    referenca
0       "TGCATGCA"  niz1
1       "TGCATGCA"  niz2
---
Dakle, pregazili smo vrednost "ATCGATCG" i ona se više ne nalazi u memoriji!
Nakon izvršenog izraza niz2 = niz1,
vrednost iz niz1 ("TGCATGCA") se dodeljuje referenci niz2
Memorija će izgledati isto:
---
adresa  vrednost    referenca
0       "TGCATGCA"  niz1
1       "TGCATGCA"  niz2
---
Ovo je očigledno pogrešno jer niz2 ukazuje na "TGCATGCA" a ne na "ATCGATCG".
Dakle, potrebna nam je treća promenljiva (npr. tmp).
U njoj ćemo čuvati vrednost koja će biti pregažena.
'''

tmp = niz1
niz1 = niz2
niz2 = tmp

'''
Na početku:
---
adresa  vrednost    referenca
0       "ATCGATCG"  niz1
1       "TGCATGCA"  niz2
---
tmp = niz1
---
adresa  vrednost    referenca
0       "ATCGATCG"  niz1
1       "TGCATGCA"  niz2
2       "ATCGATCG"  tmp
---
niz1 = niz2
---
adresa  vrednost    referenca
0       "TGCATGCA"  niz1
1       "TGCATGCA"  niz2
2       "ATCGATCG"  tmp
---
niz2 = tmp
---
adresa  vrednost    referenca
0       "TGCATGCA"  niz1
1       "ATCGATCG"  niz2
2       "ATCGATCG"  tmp
---
Dobili smo ispravno rešenje.
'''

print(niz1)
print(niz2)