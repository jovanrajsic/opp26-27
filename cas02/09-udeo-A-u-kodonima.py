'''
Zadatak: izdvojiti prva dva kodona i poslednja dva kodona iz genetskog koda i naći procenat adenozina u izdvojenim nukleotidama.
Jedan kodon čine tri uzastopne nukleotide.
Dakle, dva kodona čine šest uzastopnih nukleotida, zato indeksiramo sa 6.
'''
genetski_kod = 'ATGACATAGACTTAGCT'
#1. nacin:
prva_dva_kodona = genetski_kod[:6]
print(prva_dva_kodona)
'''
U Pajtonu moguće je indeksirati i sa negativnim brojevima.
-1 indeksira poslednji karakter u stringu, -2 indeksira pretposlednji karakter itd.
Na primeru stringa 'ATGAACAT' indeksi bi izgledali ovako:
---
pozitivni   negativni   karakter
0           -8          A
1           -7          T
2           -6          G
3           -5          A
4           -4          A
5           -3          C
6           -2          A
7           -1          T
---
Dakle, npr. poslednji karakter u stringu x='ATGAACAT' se može dobiti i sa
x[-1]
i sa
x[7].
Na primer, x[-6:] bi bilo 'GAACAT', što je isto što i x[2:].
Pošto u zadatku treba da nađemo poslednja dva kodona, zgodnije je indeksirati genetski_kod sa negativnim brojem.
'''
poslednja_dva_kodona = genetski_kod[-6:]
print(poslednja_dva_kodona)
procenat_A_prva_dva = prva_dva_kodona.count('A')/len(prva_dva_kodona)*100
procenat_A_poslednja_dva = poslednja_dva_kodona.count('A')/len(poslednja_dva_kodona)*100
print('A cini',procenat_A_prva_dva,'procenata prva 2 kodona')
print('A cini',procenat_A_poslednja_dva,'procenata poslednja 2 kodona')
#2. nacin
'''
Funkcija count pored prvog parametra koji je podstring kojeg brojimo,
može da ima i dodatne parametre kojima definišemo start i stop,
odnosno poziciju od koje počinjemo pretragu (uključujući tu poziciju)
i poziciju na kojoj završavamo pretragu (isključujući tu poziciju).
'''
print(genetski_kod.count('A',0,6))
procenat_A_prva_dva = (genetski_kod.count('A',0,6) / 6) *100
procenat_A_poslednja_dva = ((genetski_kod.count('A',-6)) / 6)*100
print('A cini',procenat_A_prva_dva,'procenata prva 2 kodona')
print('A cini',procenat_A_poslednja_dva,'procenata poslednja 2 kodona')
