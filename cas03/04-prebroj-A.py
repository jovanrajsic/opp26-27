f = open('kodovi.txt','r')
izlaz = open('prebrojano-A.txt','w')

'''
Za razliku od f.read() koji vraća jedan string sa sadržajem fajla,
f.readlines() vraća niz stringova gde jedan string predstavlja jedan red iz fajla.
Na primer, ako je sadržaj fajla
---
Dobar
Dan
Svima
---
f.readlines() bi vratio niz:
---
0   "Dobar"
1   "Dan"
2   "Svima"
---
Kroz taj niz možemo da iteriramo pomoću for ... in petlje.
'''
for linija in f.readlines():
    linija_izlaz = linija.rstrip() +': ima ' + str(linija.count('A')) +'A\n'
    izlaz.write(linija_izlaz)

izlaz.close()
f.close()