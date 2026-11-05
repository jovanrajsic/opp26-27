'''
Zadatak: U stringu ATGCTGATGATA zameniti A->T, T->G, G->A
   ATGCTGATGATA
-> TGACGATGATGT
'''

#Podzadatak: u stringu ATGCTGATGATA zameniti A->T
'''
Funkcija replace radi nad stringovima.
Kao prvi argument prima karakter koji se zamenjuje.
Kao drugi argument prima karakter kojeg postavljamo umesto zamenjenih karaktera.
replace vraća izmenjen string.
'''
genetski_kod = 'ATGCTGATGATA'
print('Pocetni kod:', genetski_kod)
genetski_A_u_T = genetski_kod.replace('A','T')
print('Kada zamenimo A->T dobijamo:',genetski_A_u_T)

'''
Originalan zadatak:
Problem je ako radimo replace('A','T'),
pa onda replace('T','G') jer ne postoji razlika
izmedju novog i originalnog 'T'.
Primer:
Početni string: ATGCTGATGATA
Nakon replace('A', 'T'): TTGCTGTTGTTT
Nakon replace('T', 'G'): GGGCGGGGGGGG
Resenje: Uradimo replace('A','t'), replace('T', 'g') i replace('G', 'a') i na kraju upper().
Primer:
Početni string: ATGCTGATGATA
Nakon replace('A','t'):     tTGCTGtTGtTt
Nakon replace('T', 'g'):    tgGCgGtgGtgt
Nakon replace('G', 'a'):    tgaCgatgatgt
Nakon upper():              TGACGATGATGT
'''
print('Sada radimo A->T, T->G, G->A')
novi_genetski_kod = genetski_kod.replace('A','t')
novi_genetski_kod = novi_genetski_kod.replace('T','g')
novi_genetski_kod = novi_genetski_kod.replace('G','a')
print('Novi genetski kod je:', novi_genetski_kod.upper())