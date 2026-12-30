'''
Rečnik d sadrži broj pojavljivanja četiri nukleotida. Prvi prolaz sabira
sve njegove vrednosti, a sledeći sabira vrednosti za izabrane ključeve.
Lista keys sadrži i TC i X, kojih nema u d; get(key, 0) im zato pridružuje
nulu umesto da izazove grešku.

Posle toga se u d dodaje ključ U. Poziv get('X') bez podrazumevane
vrednosti vraća None, dok get('X', 0) vraća broj koji može da se sabira.
Završni primer primenjuje isti obrazac na sekvencu AATGAA: za svaki znak
se uzima dosadašnji broj iz brojevi i uvećava za jedan.
'''
d = {'A': 8, 'T': 2, 'C': 7, 'G': 1}

# values() daje 8, 2, 7 i 1; count postepeno postaje njihov zbir.
count = 0
for value in d.values():
    count += value

print(count)

keys = ['A', 'C', 'TC', 'X', 'G']
count = 0
for key in keys:
    # TC i X nisu ključevi u d, pa doprinose nulom.
    count += d.get(key, 0)

print(count)

d['U'] = 3
print(d)
print(d['U'])

print(d.get('X'))

x = d.get('X', 0)
count += x

print(count)

sekvenca = "AATGAA"
brojevi = {}
for nukleotid in sekvenca:
    # Prvo pojavljivanje počinje od 0; svako naredno uvećava isti brojač.
    brojevi[nukleotid] = brojevi.get(nukleotid, 0) + 1
print(brojevi)
