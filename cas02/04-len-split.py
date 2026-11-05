x = "Biologija"
print(len(x))
'''
U Pajtonu je moguće izdvojiti deo stringa (podstringa).
Notacija za izdvajanje podstringa je sledeća:
x[start:stop]
gde su start i stop početna i krajnja pozicija karaktera koje izdvajamo.
Bitno je naglasiti sledeće:
--1. Brojanje karaktera počinje od nule, a ne od jedinice.
Primer: karakteri stringa
"Biologija"
se broje na sledeći način:
0 B
1 i
2 o
3 l
4 o
5 g
6 i
7 j
8 a
--2. karakter na poziciji start se uključuje u podstring
--3. karakter na poziciji stop se isključuje iz podstringa
Primer: za string
x = "Biologija"
podstring "log" bi mogli da izdvojimo sa
x_podstring = x[3:6]
--4. Ako izostavimo start, podrazumeva se da je start=0.
Primer:
x[:6] bi vratilo podstring "Biolog".
--5. Ako izostavimo stop, podrazumeva se da je stop=len(x).
Primer:
Pošto je len(x)=9, x[3:] bi bilo isto što i x[3:9].
x[3:] bi vratilo podstring "logija".
'''
y1 = x[3:6] # "log"
y2 = x[:6] # "Biolog"
y3 = x[3:] # "logija"
print(y1)
print(y2)
print(y3)
puno_ime = "Jovan Milan Rajšić"
'''
Funkcija split radi nad stringovima.
split kao argument uzima tzv. delimiter.
Na osnovu delimitera (npr. " " odnosno razmak) funkcija deli originalni string.
Rezulat je niz podstringova koji su dobijeni razdvajanjem na osnovu delimitera.
Na primer, za string
"Jovan Milan Rajšić"
i delimiter
" "
split će vratiti niz
0 "Jovan"
1 "Milan"
2 "Rajšić"
'''
ime = puno_ime.split(' ')[0]
srednje_ime = puno_ime.split(' ')[1]
prezime = puno_ime.split(' ')[2]
print(ime)
print(srednje_ime)
print(prezime)