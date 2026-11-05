#Ceste greske:

# pogrešno ime funkcije - javlja se greška
# prin('Cao svima')
print('Cao svima')

# ime promenljive može sadržati samo slova, brojeva i donje crte
# takođe ime promenljive ne može početi brojem
# ime-prezime = 'Ja sam Jovan Rajšić'
# print(ime-prezime)
# ime promenljive ne može sadržati razmak u sebi
# ime prezime = 'Ja sam Jovan Rajšić'
# print(ime prezime)

ime_prezime = 'Ja sam Jovan Rajšić'
imePrezime = 'Ja sam Jovan Rajšić'
ImePrezime = 'Ja sam Jovan Rajšić'

print(ime_prezime)
print(imePrezime)
print(ImePrezime)

ukupnoEspb = 300
# ne mogu se nadovezati string i broj sa znakom plus, javlja se greška
# studije = 'Dao sam ' + ukupnoEspb + ' ESPB poena'
# mora se broj pretvoriti u string sa funkcijom str
studije = 'Dao sam ' + str(ukupnoEspb) + ' ESPB poena'
print(studije)