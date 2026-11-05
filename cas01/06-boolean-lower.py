'''
Operator za proveru jednakosti dve vrednosti je ==.
Na primer:
1 == 2
Ovaj izraz vraća vrednost False,
1 == 1
Ovaj izraz vraća vrednost True.
Vrednosti True i False su tipa Boolean.
Boolean je tip podataka koji ima samo te vrednosti - True i False.
Dodela vrednosti (=) nije isto što i provera jednakosti (==)
Na primer:
a = 1
Vrednost 1 dodeljujemo promenljivoj a
a == 1
Ako je vrednost promenljive a jednaka vrednosti 1, izraz je True, u suprotnom je False.
'''
print(1 == 2)
print(1 == 1)
a = 1
print(a == 1)
'''
Provera jednakosti može da se izvrši i nad stringovima.
Primeri:
"abc" == "abc" vraća True
"ABC" == "abc" vraća False (provera je osetljiva na velika i mala slova)
Ako želimo da pretvorimo sve karaktere iz stringa u velika slova možemo da koristimo funkciju upper.
Ako želimo da pretvorimo sve karaktere iz stringa u mala slova možemo da koristimo funkciju lower.
'''
print("abc" == "abc")
print("ABC" == "abc")
s1 = "ABC"
s2 = "abc"
print(s1.lower() == s2)
print(s1 == s2.upper())
