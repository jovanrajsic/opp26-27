'''
Ista lista pristupnih kodova proverava se na dva različita načina.
Obrazac opisuje identifikator: prvi znak mora biti slovo ili donja crta,
a svaki naredni znak može biti slovo, cifra ili donja crta.

Prvi prolaz koristi search, pa je dovoljno da se takav identifikator
pojavi kao podniz. Na primer, kod "45da" prolazi zbog podniza "da".
Drugi prolaz koristi fullmatch i prihvata samo kodove koji u celini
odgovaraju obrascu; zato "45da" i nizovi sastavljeni samo od cifara
ne prolaze tu proveru.
'''
import re

# Prvi skup dopušta slova i _, a drugi dodaje cifre za ostatak imena.
obrazac = r"[a-zA-Z_][a-zA-Z0-9_]*"
pristupni_kodovi = [
    "xkn59438", "yhdck2", "eihd39d9", "chdsye847", "hedle3455",
    "xjhd53e", "45da", "de37dp", "123123123", "12333"
]

print("Kodovi koji sadrže podnisku nalik identifikatoru:")
for kod in pristupni_kodovi:
    # search može pronaći podudaranje i unutar dužeg koda.
    if re.search(obrazac, kod):
        print(kod)

print("Kodovi koji su u celini validni identifikatori:")
for kod in pristupni_kodovi:
    # fullmatch zahteva da se obrazac poklapa od prvog do poslednjeg znaka.
    if re.fullmatch(obrazac, kod):
        print(kod)
