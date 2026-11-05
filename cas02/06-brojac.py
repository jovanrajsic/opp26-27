genetski_kod = 'ATAGCATGACATAG'
'''
Funkcija count radi nad stringovima.
Kao argument uzima podstring kojeg brojimo u stringu.
count vraća broj podstringova unutar stringa.
Na primer u stringu:
'ATAGCATGACATAG'
podstring 'A' se nalazi 6 puta, tako da bi count vratio broj 6.
'''
broj_A = genetski_kod.count('A')

#1. nacin:
print('Ponavljanja baze A ima:',broj_A)
#2.nacin:
print('Ponavljanja baze A ima: ' + str(broj_A))