'''
Zadatak: naći koji procenat genetskog koda čini par nukleotida "AT".
Očekivani izlaz:
Par nukleotida "AT" se u genetski_kod nalazi 3 puta, odnosno ti parovi pokrivaju 6 nukleotida.
Ukupan broj nukleotida u genetski_kod je 16.
Procenat genetskog koda koji čini "AT" je (2*3/16)*100% = 37.5%.
'''
genetski_kod = 'ATAGCTGACATGCATG'
'''
Pomoću funkcije count možemo da nađemo broj podstringova "AT" koji se nalaze u genetski_kod.
'''
broj_AT = genetski_kod.count('AT')
'''
Pomoću funkcije len() možemo naći ukupan broj nukleotida u genetskom kodu.
'''
ukupna_duzina = len(genetski_kod)
'''
broj_AT množimo sa 2 jer 'AT' podniz sadrži 2 nukleotide.
'''
procenat_AT = (2*broj_AT/ukupna_duzina)*100
print('AT cini',str(procenat_AT) + '% genetskog koda',genetski_kod)