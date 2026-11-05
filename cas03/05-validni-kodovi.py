'''
Zadatak - proveriti da li su genetski kodovi iz fajla potencijalni-kodovi.txt validni, odnosno da li sadrži samo A, T, C i G nukleotide.
Jedan red u fajlu predstavlja jedan genetski kod.
Rezultate upisati u fajl validacija-kodova.txt.
'''

ulaz = open('potencijalni-kodovi.txt','r')
izlaz = open('validacija-kodova.txt','w')

for linija in ulaz.readlines():
    linija_bez_novog_reda = linija.rstrip()
    linija_izlaz = linija_bez_novog_reda
    '''
    Validnost genetskog koda možemo proveriti tako što izbrojimo koliko ima A, T, C i G nukleotida i uporedimo taj broj sa ukupnim brojem nukleotida.
    Ako taj broj nije isti, postoji neki karakter (npr "H", "&" i slično) koji ne predstavlja nukleotidu, pa kod nije validan.
    '''
    if linija_bez_novog_reda.count('A') + linija_bez_novog_reda.count('G') + linija_bez_novog_reda.count('C') + linija_bez_novog_reda.count('T') == len(linija_bez_novog_reda):
        linija_izlaz+= " je validan\n"
    else:
        linija_izlaz+= " nije validan\n"
    izlaz.write(linija_izlaz)

ulaz.close()
izlaz.close()