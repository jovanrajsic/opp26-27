'''
get_proteins_from_dnk čita dnk počevši od indeksa 0 i uzima po tri znaka
za jedan kodon. upper() omogućava da se kodoni iz malih slova pronađu u
rečniku gencode, čiji su ključevi napisani velikim slovima. Ako kodona
nema u rečniku, get vraća X; to obuhvata i neispravan ili nepotpun kodon.
Svaka prevodna oznaka se dodaje u proteins, a istovremeno se ispisuje.

Stop-kodoni su u gencode označeni znakom _, ali funkcija nastavlja kroz
ostatak niza. Primeri ispod proveravaju velika i mala slova, nepoznate
znake i poslednji isečak koji sadrži samo dva nukleotida.
'''
def get_proteins_from_dnk(dnk, gencode):
    proteins = ""

    print('Kodoni -> proteini:')

    for i in range(0, len(dnk), 3):
        # Poslednji isečak može biti kraći od tri znaka.
        codon = dnk[i:i + 3].upper()
        aa = gencode.get(codon, 'X')
        proteins += aa
        print(f'{codon} -> {aa}')

    return proteins


dnk = "ATGTGACGTGAGTGCGTGAGCGTAGACGTGACGTG"

gencode = {
    'ATA': 'I', 'ATC': 'I', 'ATT': 'I', 'ATG': 'M',
    'ACA': 'T', 'ACC': 'T', 'ACG': 'T', 'ACT': 'T',
    'AAC': 'N', 'AAT': 'N', 'AAA': 'K', 'AAG': 'K',
    'AGC': 'S', 'AGT': 'S', 'AGA': 'R', 'AGG': 'R',
    'CTA': 'L', 'CTC': 'L', 'CTG': 'L', 'CTT': 'L',
    'CCA': 'P', 'CCC': 'P', 'CCG': 'P', 'CCT': 'P',
    'CAC': 'H', 'CAT': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'CGA': 'R', 'CGC': 'R', 'CGG': 'R', 'CGT': 'R',
    'GTA': 'V', 'GTC': 'V', 'GTG': 'V', 'GTT': 'V',
    'GCA': 'A', 'GCC': 'A', 'GCG': 'A', 'GCT': 'A',
    'GAC': 'D', 'GAT': 'D', 'GAA': 'E', 'GAG': 'E',
    'GGA': 'G', 'GGC': 'G', 'GGG': 'G', 'GGT': 'G',
    'TCA': 'S', 'TCC': 'S', 'TCG': 'S', 'TCT': 'S',
    'TTC': 'F', 'TTT': 'F', 'TTA': 'L', 'TTG': 'L',
    'TAC': 'Y', 'TAT': 'Y', 'TAA': '_', 'TAG': '_',
    'TGC': 'C', 'TGT': 'C', 'TGA': '_', 'TGG': 'W'
}

proteins = get_proteins_from_dnk(dnk, gencode)
print(proteins)

dnk = "atgtgtgcgagtgcgagt"
proteins = get_proteins_from_dnk(dnk, gencode)
print(proteins)

print(dnk)

dnk = "ATGCTGCGXGTAGCGKASTG"
proteins = get_proteins_from_dnk(dnk, gencode)
print(proteins)

dnk = "ATCATCAT"
proteins = get_proteins_from_dnk(dnk, gencode)
print(proteins)
