genetski_kod = 'ATGCATGCATGCATAG'

'''
Funkcija find radi nad stringovima.
Kao argument prima podstring kojeg tražimo.
find vraća poziciju prvog pojavljivanja datog podstringa (pretraga s leva na desno).
Ako se podstring ne pojavljuje vraća -1.
'''
prvo_pojavljivanje_C = genetski_kod.find('C')
print('C se prvi put pojavljuje na poziciji:',prvo_pojavljivanje_C)

prvo_pojavljivanje_AT = genetski_kod.find('AT')
print('AT se prvi put pojavljuje na poziciji:',prvo_pojavljivanje_AT)

'''
Za razliku od find, rfind vraća poziciju poslednjeg pojavljivanja datog podstringa (pretraga s desna na levo).
Ako se podstring ne pojavljuje isto vraća -1.
'''
poslednje_pojavljivanje_c = genetski_kod.rfind('C')
print('C se poslednji put pojavljuje na poziciji:', poslednje_pojavljivanje_c)
