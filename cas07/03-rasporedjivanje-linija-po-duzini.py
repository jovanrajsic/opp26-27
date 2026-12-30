'''
Program prolazi kroz .txt fajlove u folderu input i smešta svaki njihov
red u folder čiji naziv predstavlja opseg dužine reda: d10-19, d20-29 itd.
Dužina se meri nad celim stringom line, pa se u nju računa i znak za novi
red kada je prisutan. Redovi kraći od 10 ili duži od 99 znakova se preskaču.

file_index se uvećava pri svakom izlaznom fajlu, zato imena fajlova ostaju
jedinstvena i kada više redova upadne u isti opseg. Izlazni folder se
kreira tek kada je pronađen red za taj opseg; exist_ok omogućava ponovno
pokretanje primera bez ručnog uklanjanja već postojećih foldera.
'''
import os

path = "input"
file_index = 0

for file_name in os.listdir(path):
    file_path = os.path.join(path, file_name)
    if file_name.endswith('.txt') and os.path.isfile(file_path):
        with open(file_path, 'r') as input_file:
            for line in input_file:
                # Len uključuje i završni znak novog reda iz fajla.
                line_len = len(line)
                for start in range(10, 100, 10):
                    # Opseg uključuje start, ali ne uključuje start + 10.
                    if start <= line_len < start + 10:
                        output_dir = f"d{start}-{start + 9}"
                        os.makedirs(output_dir, exist_ok=True)
                        output_path = os.path.join(
                            output_dir, f"{file_index}.txt"
                        )
                        with open(output_path, 'w') as output_file:
                            file_index += 1
                            output_file.write(line)
                        # Red je već upisan u odgovarajući opseg.
                        break
