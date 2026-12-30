'''
Sekvenca je pretražena za start-kodonom ATG. re.search vraća prvo
podudaranje koje pronađe ili None ako se kodon ne nalazi u sekvenci.
Uslovni blok sprečava poziv group() ili start() kada podudaranja nema.
Za sekvencu CCGATGAACTGA pronađeno podudaranje je ATG, a indeks je 3
(indeksi stringa počinju od nule).
'''
import re

sekvenca = "CCGATGAACTGA"
podudaranje = re.search(r"ATG", sekvenca)
if podudaranje:
    # group() vraća pronađeni deo, a start() njegov početni indeks.
    print("Pronađen kodon:", podudaranje.group())
    print("Početni indeks:", podudaranje.start())
