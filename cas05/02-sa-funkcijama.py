'''
Zadatak: ištampati procenat adenozina u dnk sekvencama iz fajla dna.txt
Očekujemo rezultat 25%

Ovog puta ćemo izdvojiti funkcionalnost programa u dve funkcije:
1. replace - kao ulaz prima ime fajla, kao izlaz daje obradjeni tekstualni sadržaj fajla u jednom redu
2. a_percent - kao ulaz prima tekstualni sadržaj (nukleotide), kao izlaz daje procenat nukleotida adenozina.
'''
def replace(ime_fajla):
    fajl = open(ime_fajla, "r")
    txt = fajl.read()
    fajl.close()
    new_txt = txt.replace("\n", "")
    return new_txt

def a_percent(dnk):
    a_count = dnk.count('A')
    total_count = len(dnk)
    a_percent = a_count / total_count * 100
    return a_percent

'''
Funkcije se definišu sa ključnom rečju "def".
Nakon toga sledi ime funkcije, koje se zadaje kao i ime promenljive.
Zatim se u zagradama navodi 0,1 ili više parametara.
Povratna vrednost se definiše nakon ključne reči "return".
Funkcija može da ima 0 povratnih vrednosti (return može da se izostavi). Na primer:
---
def dodaj_200(x):
    x += 200
---
nema povratnu vrednost.
Bitno je naglasiti da parametri važe samo u opsegu funkcije, van funkcije oni nisu definisani.
Primer:
---
def f(x):
    return x
print(x)
---
bi vratilo grešku jer parametar x važi samo u opsegu funkcije f, odnosno u tom bloku koda.
Međutim, moguće je u funkciji pristupiti nekoj promenljivoj izvan funkcije, na primer:
---
y = 4
def g(x):
    return x*y
print(g(2))
---
bi bio ispravan kod i u terminalu bi se ispisao broj 8.
'''

new_txt = replace("dna.txt")
a_p = a_percent(new_txt)
print(a_p, "%")