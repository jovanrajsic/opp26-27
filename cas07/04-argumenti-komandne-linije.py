'''
Broji sva pojavljivanja k-mera u fajlovima iz foldera input.
Primer pokretanja iz cas07:
python3 04-argumenti-komandne-linije.py 3 2
Prvi broj je dužina prozora k, a drugi je cutoff. Za sekvencu ATATC i
k=3 nastaju prozori ATA, TAT i ATC, jer se pomeramo za jedno mesto.
'''
import os
import sys

# sys.argv[0] je ime skripte; argumenti k i cutoff su na indeksima 1 i 2.
if len(sys.argv) < 3:
    print("Greška: Potrebna su dva argumenta")
    sys.exit(1)

# Argumenti su stringovi, pa ih pretvaramo u brojeve pre upotrebe.
k = int(sys.argv[1])
cutoff = int(sys.argv[2])
if k <= 0:
    print("Greška: dužina k-mera mora biti pozitivan broj")
    sys.exit(1)

path = "input"

num_of_kmers = 0
occurrences = {}
for file_name in os.listdir(path):
    file_path = os.path.join(path, file_name)
    if os.path.isfile(file_path):
        with open(file_path, 'r') as input_file:
            for line in input_file:
                stripped = line.rstrip()
                # Kratak red daje 0 prozora; max sprečava negativan broj.
                number_in_line = max(0, len(stripped) - k + 1)
                num_of_kmers += number_in_line
                for i in range(number_in_line):
                    kmer = stripped[i:i + k]
                    # Prvo pojavljivanje počinje od 0, pa se brojač uveća.
                    occurrences[kmer] = occurrences.get(kmer, 0) + 1

print("Ukupan broj k-mera:", num_of_kmers)
for kmer, count in occurrences.items():
    # Uslov je strogo veći: k-mer koji se pojavi tačno cutoff puta izostaje.
    if count > cutoff:
        print(f'{kmer}:{count}')
