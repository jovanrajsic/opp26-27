elem1 = 1
elem2 = 2

'''
Liste u Pajtonu se definišu sa uglastim zagradama.
Unutar uglastih zagrada se definišu elementi liste.
Elementi liste mogu biti svi tipovi: brojevi, string, boolean, pa i druge liste.
'''
list1 = [1, 2, 3, 4]
list2 = ["Zdravo", "Svete"]
list3 = [True, False]
# Elementi u jednoj listi mogu biti različitih tipova.
list4 = [1, "Zdravo", True]

# Pristup elementima liste 
print(list4[0])


'''
Funkcija index se poziva nad listom.
Kao argument prima element niza čiju poziciju (indeks) tražimo.
index vraća poziciju elementa, ili -1 ako element ne postoji u nizu.
'''
i = list2.index("Zdravo")
print(i)

# Indeksiranje funkcioniše na isti način kao kod stringova.
list5 = list1[1:4]
print(list5)

'''
Funkcija append dodaje element zadat prvim argumentom na poslednje mesto u listi.
'''
list1.append(5)
print(list1)
'''
Funkcija remove briše prvi element u listi čija je vrednost jednaka vrednosti prvog argumenta.
Oprez: u primeru
---
list1 = [2, 3, 3]
list1.remove(3)
print(list1)
---
izlaz print funkcije će biti
[2, 3]
Dakle, briše se samo jedan element.
'''
list1.remove(3)
print(list1)
'''
Funkcija insert umeće na poziciju datoj prvim argumentom vrednost datu drugim argumentom.
Na primer:
list1 = [1, 2, 4, 5]
list1.insert(2, 3)
će umetnuti vrednost 3 na poziciji 2, a ostale elemente od pozicije 2 do kraja pomeriti ka desno:
[1, 2, 3, 4, 5]
'''
list1.insert(2, 3)
print(list1)
'''
Funkcija pop briše element sa pozicije datom prvim argumentom, i tu vrednost vraća.
'''
pop_element = list1.pop(1)
print(list1)
print(len(list1))
print("Pop element:", pop_element)

'''
Isto kao kod stringova, operator + služi za nadovezivanje listi.
'''
list6 = list1 + list2
print(list6)
print(list1)
print(list2)

'''
Funkcija reverse obrće redosled elemenata niza tako da poslednji bude prvi, pretposlednji drugi itd.
Primetiti da funkcija reverse menja niz nad kojim je pozvana.
U ovom slučaju pošto je pozvan list6.reverse(), list6 će se obrnuti.
'''
list6.reverse()
print(list6)
list6.reverse()
print(list6)

dna = "ATCG"
'''
list() možemo da koristimo da pretvorimo element u listu, ako je to moguće.
Na primer, to možemo da radimo sa tipom string.
'''
list_dna = list(dna)
# ['A', 'T', 'C', 'G']
list_dna.reverse()
print(list_dna)
# izlaz: ['G', 'C', 'T', 'A']
'''
Napomena: funkciju join možete da preskočite, neće doći na kolokvijumima ni ispitu.
Funkcija join prima kao argument niz string-ova, i spaja ih u jedan string.
Između tih elemenata dodaje string nad kojim se poziva funkcija.
Primer:
---
x = "-".join(["a", "b", "c"])
print(x)
---
Izlaz ovog programa je string
"a-b-c".
U primeru ispod se poziva join nad praznim stringom (""), pa se između elemenata niza ne dodaje ništa.
Na taj način možemo da spojimo niz stringova u jedan string.
'''
str_dna = "".join(list_dna)
print(str_dna)

'''
Funkcija sort sortira rastuće listu nad kojom je pozvana.
Na primer:
---
list1 = [4, 5, 3]
list1.sort()
print(list1)
---
Izlaz ovog programa je lista
[3, 4, 5]
Rastuće sortirano - manje vrednosti na manjim pozicijama, veće vrednosti na većim pozicijama
'''
list1.sort()
print(list1)
list1.insert(1, 10)
print(list1)
list1.sort()
print(list1)
list1.insert(1, 2)
print(list1)
'''
Funkcija sort može da primi imenovani parametar reverse. Ako je reverse=True, lista se sortira opadajuće.
Opadajuće sortirano - veće vrednosti na manjim pozicijama, i obrnuto.
'''
list1.sort(reverse=True)
print(list1)

list7 = []
'''
Funkcija range vraća niz brojeva definisan parametrima.
range(stop) - vraća niz [0, 1, ... ,stop-1]
range(start, stop) - vraća niz [start, start+1, ... , stop-1]
Obično se koristi u for petljama kao brojač iteracija.
'''
for i in range(7):
    list7.append(i)

print(list7)
'''
Oprez: voditi računa o ugnježđavanju.
Na primer, ako izraz print(list7) ugnezdimo na sledeći način:
---
for i in range(7):
    list7.append(i)

    print(list7)
---
a ne kao u prethodnom primeru,
taj izraz se neće izvršiti jednom, nego prilikom svake iteracije for petlje,
zato što je izraz ugnežđen u blok koda for petlje.
U tom slučaju ispisi bi bili sledeći:
iteracija   ispis
0           [0]
1           [0, 1]
2           [0, 1, 2]
...
6           [0, 1, 2, 3, 4, 5, 6]
'''