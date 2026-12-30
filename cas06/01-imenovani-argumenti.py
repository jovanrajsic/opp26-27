'''
Funkcija proc vraća procenat pojavljivanja traženog nukleotida u dnk.
Drugi parametar ima podrazumevanu vrednost 'A', pa proc(dnk) računa udeo
adenozina; imenovani poziv proc(dnk, nukleotida='T') računa udeo timina.
Rezultat se izražava kao procenat od 0 do 100. Funkcija pretpostavlja da
dnk nije prazan, jer se broj pojavljivanja deli ukupnom dužinom.

U glavnom delu programa početni niz ima tri A od pet znakova, pa je udeo
A jednak 60%. While-petlja dodaje po jedan T. Broj A ostaje isti, dok se
dužina niza povećava, zato se procenat smanjuje. Posle svakog dodavanja
uslov se ponovo računa; petlja staje čim procenat postane manji od 20%.
Zatim se konačni procenat svrstava u jednu od tri kategorije.
'''
def proc(dnk, nukleotida='A'):
    c = dnk.count(nukleotida)
    uk_duz = len(dnk)

    return c / uk_duz * 100


dnk = "AATGA"

# Očekivani rezultat je 3 / 5 * 100, odnosno 60.
assert proc(dnk) == 60
# Imenovano navođenje parametra pokazuje da se može tražiti i drugi znak.
print("Udeo T:", proc(dnk, nukleotida='T'), "%")

# Sa početnim nizom uslov je tačan: 60% je veće ili jednako 20%.
stmt = proc(dnk) >= 20

while stmt:
    print(dnk)
    dnk += 'T'
    # Dodat je T, pa se dužina povećala, a broj A ostao nepromenjen.
    stmt = proc(dnk) >= 20

# Granice su poređane rastuće, pa se ispisuje samo prva odgovarajuća oznaka.
if proc(dnk) < 30:
    print("Nizak sadržaj")
elif proc(dnk) < 40:
    print('Srednji sadržaj')
else:
    print('Visok sadržaj')

# Ovaj uslov proverava samo prefiks; u ovom primeru početak niza ostaje AA.
if dnk.startswith('AA'):
    print(dnk)
