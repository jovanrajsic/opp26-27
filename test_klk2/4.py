'''
Zadatak 4 — Files, programs and user input (10 poena)

Program treba da prima dva argumenta komandne linije: ime ulaznog fajla
i ime izlaznog fajla. Na primer:

python 4.py sekvence.txt rezultat.txt

Ulazni fajl sadrži po jednu DNK sekvencu u svakom redu. Za svaki neprazan
red izračunati dužinu sekvence i procenat G i C nukleotida, pa rezultate
upisati u izlazni fajl. Prazne redove preskočiti. Ulazni redovi sadrže
velika slova A, T, C i G.

Svaki red izlaza treba da sadrži redni broj obrađene sekvence, njenu
dužinu i GC procenat, odvojene tabulatorima (\t). GC procenat ispisati uz znak %.

Primer za sekvencu ATGC:
1    4    50.00%

Redni brojevi treba da budu uzastopni i da broje samo neprazne sekvence.
Obavezno proveriti da li su prosleđena oba argumenta komandne linije.
Fajlove otvarati tako da se zatvore i po završetku obrade.
'''
