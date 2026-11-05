x=3
y=4
print(x+y)
x=5
print(x+y)
'''
U Pajtonu je moguće uraditi:
x = 3
x = "Zdravo"
i Pajton neće javiti nikakvu grešku.
Međutim, korišćenje ove mogućnosti nije poželjno.
Lako može doći do zabune na šta zapravo x pokazuje.
'''
x="Zdravo"
'''
Primer
print(x+" "+y)
bi javio grešku jer string i broj ne mogu da se nadovežu sa operatorom +.
Zato je potrebno pretvoriti broj y u string sa funkcijom str(y).
'''
print(x+" "+str(y))