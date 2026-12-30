'''
Zadatak 1 — Conditional tests (10 poena)

Za svaku sekvencu iz niza sekvence odrediti procenat G i C nukleotida.
Zatim ispisati jednu od poruka:

- "neispravna sekvenca" ako je sekvenca prazna ili sadrži znak
  različit od A, T, C i G;
- "nizak GC sadržaj" ako je procenat manji od 40;
- "srednji GC sadržaj" ako je procenat najmanje 40, a manji od 60;
- "visok GC sadržaj" ako je procenat najmanje 60.

Sekvence su napisane velikim slovima. Procenat računati kao
(broj G + broj C) / dužina sekvence * 100.

Ispisati po jedan red za svaku sekvencu, oblika:
<sekvenca>: <poruka>

Primer: za sekvencu "ATGC" očekivani ispis je:
ATGC: srednji GC sadržaj

Za sekvencu "GGCC" očekivani ispis je:
GGCC: visok GC sadržaj
'''
sekvence = ["ATGC", "GGCC", "ATAT", "GCTAGC", "", "ATGN"]
