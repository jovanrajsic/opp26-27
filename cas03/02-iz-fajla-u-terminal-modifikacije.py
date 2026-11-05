f = open('01.txt','r')
tekst_za_terminal = 'Ovo je pocetak citanja fajla 01.txt\n'

'''
Izraz
x += y
je isto što i
x = x + y.
U slučaju stringova nadovezujemo string y na postojeći string x.
Funkcija rstrip radi nad stringovima.
Ne prima argumente i vraća string bez belih znakova (razmaci, tabulacije, novi redovi) na svom kraju.
Na ovaj način brišemo novi red na kraju sadržaja fajla.
'''
tekst_za_terminal +=  f.read().rstrip()
tekst_za_terminal += '\n'
tekst_za_terminal += "Ovo je kraj citanja fajla 01.txt"

print(tekst_za_terminal)

f.close()