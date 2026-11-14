'''
Putanja fajla definiše gde se on nalazi u računaru.
Postoje dva tipa putanja:
1. relativne - u odnosu na folder gde pokrećemo program
npr. ako pokrećemo program u istom folderu gde se nalazi fajl
relativna putanja je samo "01.txt"
2. apsolutne - puna putanja
npr. na Linux računaru to može biti "/home/user/Documents/opp/cas04/01.txt"
Putanje se čuvaju u obliku stringa. 
'''
file_path = '01.txt'
'''
Funkcija open otvara fajl čija je putanja zadata prvim argumentom u režimu zadatim drugim argumentom.
Režimi otvaranja mogu biti:
'r' - režim čitanja fajla
'w' - režim pisanja u fajl, ako fajl već postoji, piše se preko njegovog sadržaja
odnosno kursor se nakon otvaranja fajla pomera na njegov početak
'a' - režim nadovezivanja (append) na fajl, ako fajl već postoji, ne piše se preko njegovog sadržaja, već pisanje nastavlja od kraja fajla
odnosno kursor se nakon otvaranja fajla pomera na njegov kraj.
Funkcija open vraća objekat tipa File.
Oprez: print(f) u ovom slučaju neće vratiti sadržaj fajla. Za to su potrebne posebne funkcije za čitanje fajla.
'''
f = open('01.txt','r')
'''
Funkcija read se poziva nad fajlovima.
Ona nema argumenata i vraća čitav sadržaj fajla u obliku stringa.
'''
tekst = f.read()

'''
Bitno - napraviti razliku između:
1. putanje fajla    file_path   tip string
2. samog fajla      f           tip File
3. sadržaja fajla   tekst       tip string
'''

print(tekst)
# Na kraju potreban je f.close() da bi se fajl zatvorio.
f.close()