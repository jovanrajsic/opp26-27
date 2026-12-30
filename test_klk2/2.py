'''
Zadatak 2 — Regular expressions (10 poena)

U nizu sekvence potražiti sve pojave obrasca koji se sastoji od start-kodona
ATG iza kog slede tačno tri nukleotida iz skupa A, T, C i G.

Koristiti modul re i regularni izraz. Za svaku sekvencu ispisati sva
nepoklapajuća podudaranja redom, zajedno sa početnim indeksom koji vraća
metoda start(). Ispisati ih u obliku:
<sekvenca>: <podudaranje> na indeksu <indeks>

Ako u sekvenci nema podudaranja, ispisati:
<sekvenca>: nema podudaranja

Pretragu ponoviti za svaku sekvencu. Ako se obrazac u istoj sekvenci
pojavljuje više puta bez preklapanja, ispisati svako pojavljivanje.

Primer: za "CCATGCCG" očekivani ispis je:
CCATGCCG: ATGCCG na indeksu 2
'''
sekvence = [
    "ATGCAAGG",
    "CCATGCCG",
    "ATG",
    "ATGNAA",
    "ATGCGTATGAAA",
]
