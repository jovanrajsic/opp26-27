'''
Zadatak: ištampati procenat adenozina u dnk sekvencama iz fajla dna.txt
Očekujemo rezultat 25%
'''

file = open("dna.txt", "r")
txt = file.read()
file.close()
'''
Funkcija replace se može koristiti za brisanje karaktera, recimo u ovom slučaju za brisanje novih redova.
Voditi računa da funkcija replace vraća izmenjenu vrednost stringa a originalni string nad kojim je pozvana ne menja.
'''
new_txt = txt.replace("\n", "")
a_count = new_txt.count('A')
total_count = len(new_txt)
a_percent = a_count / total_count * 100
print(a_percent)
'''
Za domaći uraditi ovaj zadatak sa readlines umesto sa read.
'''