'''
Navodnici su bitni.
U Pajtonu, nizovi karaktera (stringovi) su uvek okruženi navodnicima.
Na taj način Pajton razlikuje instrukcije (poput funkcije) od podataka.
Mogu da se koriste i jednostruki i dvostruki navodnici.
Očekivani izlaz koda:
---
Cao svima.
Ja sam Jovan Rajšić
Asistent sam na MATF-u
---
Primetite da izlaz ne sadrži navodnike - oni su deo koda, a ne deo niza karaktera.
'''
print('Cao svima.')
print("Ja sam Jovan Rajšić")
print('Asistent sam na MATF-u')

'''
\n je poseban karakter za novi red u Pajtonu.
Očekivani izlaz koda:
---
Cao svima.
Ja sam Jovan Rajšić
Asistent sam na MATF-u
---
'''
print("Cao svima.\nJa sam Jovan Rajšić\nAsistent sam na MATF-u")
