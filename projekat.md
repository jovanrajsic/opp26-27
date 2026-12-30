# Projektni zadatak: analiza DNK sekvenci i klasifikacija rizika

## Cilj

Napisati program koji obrađuje DNK sekvence iz Kaggle skupa podataka, proverava da li se iz sekvence mogu ponovo izračunati njeni opisni podaci, a zatim — za napredni nivo — trenira model koji predviđa kategoriju `Disease_Risk`.

## Skup podataka

Koristi se [DNA Classification dataset na Kaggle-u](https://www.kaggle.com/datasets/miadul/dna-classification-dataset). Preuzmite fajl `synthetic_dna_dataset.csv` i smestite ga u folder `data` unutar svog projekta.

Tabela ima oko 3.000 redova. Svaki red predstavlja jedan sintetički uzorak i sadrži, između ostalog:

| Kolona | Značenje |
| --- | --- |
| `Sample_ID` | Oznaka uzorka |
| `Sequence` | DNK sekvenca sastavljena od A, T, C i G |
| `Sequence_Length` | Dužina sekvence |
| `Num_A`, `Num_T`, `Num_C`, `Num_G` | Broj pojavljivanja svakog nukleotida |
| `GC_Content`, `AT_Content` | Procenat G i C, odnosno A i T |
| `kmer_3_freq` | Opis frekvencije trojki nukleotida |
| `Mutation_Flag` | Sintetička oznaka mutacije: 0 ili 1 |
| `Class_Label` | Sintetička oznaka grupe: Human, Bacteria, Virus ili Plant |
| `Disease_Risk` | Sintetička kategorija rizika: Low, Medium ili High |

**Važno ograničenje:** skup je sintetički, a ne skup stvarnih bioloških ili kliničkih merenja. Oznake `Class_Label` i `Disease_Risk` nisu dokaz osobina stvarnih organizama ili ljudi. Rezultati se koriste samo za vežbanje programiranja i modelovanja; ne smeju se tumačiti kao medicinski zaključci.

## Početni nivo: ponovo izračunavanje osobina iz sekvence

Napisati program koji učitava CSV i za svaki red izračunava osobine direktno iz kolone `Sequence`. Za svaku sekvencu:

1. Proveriti da li je neprazna i da li sadrži samo A, T, C i G.
2. Izračunati dužinu sekvence.
3. Izbrojati A, T, C i G.
4. Izračunati GC i AT procenat: broj odgovarajućih nukleotida podeliti dužinom sekvence i pomnožiti sa 100.
5. Uporediti izračunate vrednosti sa kolonama `Sequence_Length`, `Num_A`, `Num_T`, `Num_C`, `Num_G`, `GC_Content` i `AT_Content`.

Pri poređenju procenata uzeti u obzir da su vrednosti u CSV-u možda zaokružene. Program treba da prikaže broj neispravnih sekvenci i broj redova u kojima se neka izračunata vrednost ne slaže sa vrednošću iz fajla. Ne menjati ulazni CSV: rezultate prikazati u terminalu ili upisati u poseban izveštaj.

**Ručna provera programa:** za sekvencu `AATGCC` očekuju se dužina 6, broj A = 2, T = 1, G = 1, C = 2, GC = 50% i AT = 50%. Koristiti ovakav kratak primer da se proveri računanje pre obrade celog fajla.

`kmer_3_freq` se može proveriti kao dodatni zadatak tek pošto se u opisu skupa utvrdi tačno kako je ta vrednost definisana. Ne pretpostavljati da označava ukupan broj trojki ili procenat bez potvrde.

## Napredni nivo: predviđanje kategorije `Disease_Risk`

Napraviti klasifikacioni model koji predviđa `Disease_Risk` iz osobina izračunatih iz sekvence. Ovaj nivo zahteva dodatnu Python biblioteku za mašinsko učenje, na primer scikit-learn.

1. Iz svake sekvence napraviti numeričke osobine, kao što su dužina, broj A/T/C/G, GC/AT procenat i — po želji — frekvencije odabranih k-mera.
2. Koristiti `Disease_Risk` kao ciljnu oznaku. Iz ulaznih osobina izostaviti `Disease_Risk` i `Sample_ID`. Za osnovni eksperiment koristiti samo osobine izvedene iz `Sequence`; ne koristiti `Mutation_Flag` ili `Class_Label`, jer mogu modelu otkriti informaciju povezanu sa ciljnom oznakom.
3. Podeliti podatke na trening i test skup pre treniranja. Ako se pronađu ponovljene sekvence, proveriti da iste sekvence ne završe i u trening i u test skupu.
4. Napraviti jednostavan početni model, na primer većinsku klasu, pa ga uporediti sa jednim klasifikatorom iz scikit-learn-a.
5. Rezultat prikazati pomoću matrice zabune i mera kao što su tačnost i macro F1. Objasniti koje kategorije model najčešće meša i da li je rezultat bolji od početnog modela.
6. Ukratko opisati ograničenja: model uči obrasce iz sintetički napravljenih podataka i ne može se koristiti za procenu stvarnog zdravstvenog rizika.

Ako je scikit-learn već instaliran, nije potrebno ništa dodatno instalirati. U suprotnom se može instalirati u okruženje projekta komandom `python -m pip install scikit-learn`. Ulazni CSV se može čitati Python modulom `csv`; za osnovni nivo nije neophodno koristiti pandas.

## Korišćenje GitHub Copilot-a na naprednom nivou

Copilot može da pomogne u tumačenju grešaka, predlaganju koraka za podelu podataka ili objašnjavanju rezultata. Ne prihvatati predloženi kod bez provere: student treba da može da objasni odakle dolaze ulazne osobine, šta je ciljna kolona i zašto se test podaci ne koriste tokom treniranja. Copilot nije obavezan za projekat, može se koristiti bilo koji AI asistent.

### Kako zatražiti studentski pristup

1. Napraviti ili koristiti lični GitHub nalog.
2. Otvoriti [GitHub Education benefits](https://github.com/settings/education/benefits) i izabrati **Start an application**.
3. Popuniti prijavu za studentski status. Potrebno je biti upisan u program koji dodeljuje diplomu ili drugi obrazovni stepen, imati najmanje 13 godina i priložiti dokaz o trenutnom statusu.
4. Kao dokaz se mogu priložiti, na primer, studentska legitimacija sa važećim datumom, raspored nastave, prepis ocena ili potvrda o upisu. Ako prijava traži akademsku adresu, dodati je i potvrditi na GitHub nalogu pre slanja prijave.
5. Nakon odobrenja vratiti se na [Education benefits](https://github.com/settings/education/benefits), izabrati **Learn more** u odeljku besplatnih studentskih alata i pratiti korake za aktiviranje **Copilot Student**.

Odobrenje GitHub Education prijave i aktivacija Copilot Student-a mogu biti odvojeni koraci; aktivacija može potrajati nekoliko dana. Ako se odmah prikaže samo plaćeni plan, ne završavati kupovinu — sačekati i pokušati ponovo ili kontaktirati GitHub Support.

Aktuelna uputstva i uslovi:

- [Prijava za GitHub Education kao student](https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student)
- [Aktiviranje Copilot-a za studente](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)

## Predaja

Predati:

- Python program ili programe i kratko uputstvo za pokretanje;
- izveštaj sa rezultatima početnog nivoa;
- za napredni nivo, opis ulaznih osobina, ciljane oznake, podelu trening/test i izabrane mere evaluacije;
- kratak osvrt na greške, ograničenja sintetičkog skupa i način na koji su Copilot-ovi predlozi provereni, ako je Copilot korišćen.
