'''
Broji k-mere iz svih fajlova u folderu input. Pokrenuti iz cas08:
python3 02-prebrojavanje-kmera.py 3 2
Argumenti zadaju dužinu k-mera i cutoff. K-meri su preklapajući: na
primer, k=3 za ATATC daje ATA, TAT i ATC. Svaki red se broji zasebno,
pa se k-mer ne pravi preko preloma reda.

num_of_kmers sabira broj svih mogućih prozora, a occurrences čuva broj
pojavljivanja svakog različitog k-mera. Brojač se ispisuje samo kada je
strogo veći od cutoff; tačan broj cutoff nije dovoljan za ispis.
'''
import os
import sys

if len(sys.argv) < 3:
    print("Greška: Potrebna su dva argumenta")
    sys.exit(1)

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
                # Za red kraći od k broj prozora je 0, ne negativan.
                number_in_line = max(0, len(stripped) - k + 1)
                num_of_kmers += number_in_line
                for i in range(number_in_line):
                    kmer = stripped[i:i + k]
                    # Novi k-mer počinje od 0; postojeći brojač se uvećava.
                    occurrences[kmer] = occurrences.get(kmer, 0) + 1

print("Ukupan broj k-mera:", num_of_kmers)
for kmer, count in occurrences.items():
    if count > cutoff:
        print(f'{kmer}:{count}')
