# Smart City – Tema IA 5
Două probleme de optimizare cu reprezentare reală: coordonarea semafoarelor și amplasarea stațiilor de încărcare. Datele sunt sintetice, nu măsurători ale unui oraș real.

## Instalare și rulare (macOS / Linux / Windows)
Python 3.10+; în terminal, din directorul proiectului:
```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
python3 gui.py
python3 -m unittest -v
```
Windows: activați cu `.venv\Scripts\activate` și folosiți `python` dacă `python3` nu există. Pentru GUI este necesar Tkinter (`python3 -m tkinter` verifică instalarea); CLI funcționează fără Tkinter.

## Reproducerea rezultatelor incluse
```sh
python3 main.py --population 16 --generations 20 --seed 42
python3 main.py --population 16 --generations 20 --scenario varf --seed 43
```
`--problem traffic|charging|both`, `--F`, `--CR`, `--out` sunt parametri opționali. Se generează JSON cu parametri, soluții și indicatori și PNG cu convergență/comparație. Fitness mai mic = mai bine. Nu se garantează optim global. Fișierele cu același scenariu și seed se suprascriu; folosiți `--out` pentru experimente separate.

## Structura
- `de.py`: DE/rand/1/bin implementat explicit, fără optimizator extern.
- `problems.py`: simularea cu cozi și modelul de alocare a cererii.
- `main.py`: rulare CLI, export rezultate și grafice.
- `gui.py`: interfață Tkinter opțională.
- `test_project.py`: teste deterministe, inclusiv conservarea fluxului.
- `results/`: experimente executate și rezultate reale ale modelului sintetic.

## Înainte de predare
Verificați operatorii DE cu suportul de curs (nu a fost furnizat), obțineți aprobarea temelor, testați GUI local, completați raportul cu numele și contribuțiile reale, adăugați capturi ale rulării locale și creați repository GitHub accesibil titularului, cu commit-uri autentice ale membrilor. Nu prezentați datele sintetice ca date reale.

Versiunea Matplotlib din requirements a fost actualizata la 3.11.2 conform rularii locale raportate pe Mac.
