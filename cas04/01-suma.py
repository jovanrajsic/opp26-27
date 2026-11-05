'''
Zadatak: pronaći sumu brojeva iz niza a i ispisati sumu na terminalu.
'''

a = [1, 10, 2, 4, 6, 20]

suma = 0
'''
for petlja se izvršava za svaki element iz niza a.
Postupak:
suma = 0
---početak petlje
1.
element = a[0] -> element = 1
suma += element -> suma = 0 + 1 = 1
2.
element = a[1] -> element = 10
suma += element -> suma = 1 + 10 = 11
3.
element = a[2] -> element = 2
suma += element -> suma = 11 + 2 = 13
...
6.
element = a[5] -> element = 20
suma += element -> suma = 23 + 20 = 43
---kraj petlje
'''
for element in a:
    suma += element

print(suma)