fajl_ulaz = open('01.txt','r')
fajl_izlaz = open('01-modifikovan.txt','w')

modifikovan_tekst = "Modifikovali smo 01.txt\n" + fajl_ulaz.read()
'''
Funkcija write ispisuje string dat kao prvi argument u fajl nad kojim je funkcija pozvana.
'''
fajl_izlaz.write(modifikovan_tekst)

fajl_ulaz.close()
fajl_izlaz.close()
'''
Nakon završetka programa videti sadržaj fajla 01-modifikovan.txt.
'''