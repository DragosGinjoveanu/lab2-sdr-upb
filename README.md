[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Recommender Systems - Practical Activities

Repo-ul oficial pentru laboratoarele/lucrările practice de **Sisteme de Recomandare**.

## 📚 Structura Laboratoarelor / Labs Index

| Laborator  | Tematică / Topic                                                |      Ghid (RO)       | Guide (EN) |
| :--------- | :-------------------------------------------------------------- | :------------------: | :--------: |
| **Lab 01** | Colectarea datelor implicite (HTTP & context)                   | [🇷🇴 Read](lab01/ro/) |   🇬🇧 TBA   |
| **Lab 02** | Sistem de recomandare cu Recombee - înregistrare proprietăți    | [🇷🇴 Read](lab02/ro/) |   🇬🇧 TBA   |
| **Lab 03** | Sistem de recomandare cu Recombee - trimitere items             | [🇷🇴 Read](lab03/ro/) |   🇬🇧 TBA   |
| **Lab 04** | Dezvoltarea unei ontologii în WebProtégé                        | [🇷🇴 Read](lab04/ro/) |   🇬🇧 TBA   |
| **Lab 05** | Recomandări content-based folosind cosine similarity            |        🇷🇴 TBA        |   🇬🇧 TBA   |
| **Lab 06** | Sistem de recomandare cu Recombee - interacțiuni și recomandări | [🇷🇴 Read](lab06/ro/) |   🇬🇧 TBA   |

## 🛠️ Instalare rapidă

```bash
git clone [https://github.com/GG-Academy/Recommender-Systems.git](https://github.com/GG-Academy/Recommender-Systems.git)
cd Recommender-Systems
```

## ⚙️ Pregătirea mediului de lucru (Recomandat)

Pentru a evita conflictele de dependențe, este recomandat să creați un mediu virtual Python înainte de a instala pachetele.

### 1. Crearea mediului virtual

Deschideți terminalul în directorul proiectului și rulați:

- **Windows:**

```cmd
python -m venv .venv
```

- **macOS / Linux:**

```bash
python3 -m venv .venv
```

### 2. Activarea mediului virtual

- **Windows (Command Prompt):**

```cmd
.venv\Scripts\activate
```

- **Windows (Power Shell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

- **macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Instalarea dependențelor

Cu mediul virtual activat, instalați bibliotecile necesare:

```bash
pip install -r requirements.txt
```

---

## 🚀 Rezolvări Laboratoare (Recombee)

Toate laboratoarele de mai jos folosesc SDK-ul oficial Recombee pentru Python (`recombee-api-client`), baza de date `ginjoveanu-dragos-ionut-dev` (regiunea `eu-west`) și dataset-ul **World War II Aircraft** (`ww2aircraft.csv`, 338 de înregistrări, separator `;`).

### Laborator 02 – Înregistrare proprietăți în Recombee (`lab02/`)

- **Descriere:** Definirea schemei catalogului în Recombee prin trimiterea cererilor `AddItemProperty`.
- **Proprietăți definite (9 atribute):**
  - `string`: `PrimaryRole`, `Manufacturer`, `Country`, `State`
  - `int`: `Number`, `ActiveSince`, `LastBuilt`, `Retired`, `Crew`

### Laborator 03 – Încărcarea catalogului de item-uri în Recombee (`lab03/`)

- **Descriere:** Citirea și curățarea datelor din `ww2aircraft.csv` cu `pandas`, urmată de popularea catalogului din Recombee cu toate cele **338 de aeronave**.
- **Detalii de implementare:**
  - Maparea coloanei `Name` la `itemId`, cu formatarea caracterelor speciale prin înlocuirea `/` și a spațiilor cu `-` (ex. `A-20-Havoc`, `351-354`).
  - Tratarea valorilor lipsă (`"Unknown"` pentru câmpurile `string` și `0` pentru câmpurile `int`).
  - Trimiterea optimizată prin `SetItemValues(..., cascade_create=True)` grupate în loturi (`Batch`) de câte 100 de cereri.

### Laborator 06 – Interacțiuni și Recomandări în Recombee (`lab06/`)

- **Descriere:** Generarea utilizatorilor și a interacțiunilor implicite de tip vizualizare detalii, urmată de testarea motorului de recomandare (`recombee_interactions.py`).
- **Ce a fost implementat:**
  - **Utilizatori și interacțiuni (`AddDetailView`):** S-au generat **21 de utilizatori** (`user_001` – `user_020` și `demo_user`) și **153 de interacțiuni** `AddDetailView` pe ID-urile valide din catalog (3 vizualizări inițiale pentru `demo_user` pe `130`, `143`, `2MB1` + 150 de interacțiuni generate aleatoriu), utilizatorii fiind creați automat prin `cascade_create=True`.
  - **Optimizare prin `Batch`:** Cele 153 de cereri `AddDetailView` au fost trimise în loturi (`Batch`) de maximum 100 de operații.
  - **Generarea recomandărilor (`RecommendItemsToUser`):** S-a apelat motorul de recomandare pentru `demo_user` (`count=5`, `return_properties=True`).

- **Exemplu de recomandări obținute pentru `demo_user`:**

```text
Recomandari pentru 'demo_user':
  1. itemId=Ki-83 | proprietati={'ActiveSince': 0, 'Country': 'Japan', 'Crew': 2, 'LastBuilt': 1944, 'Manufacturer': 'Mitsubishi Heavy Industries', 'Number': 4, 'PrimaryRole': 'Fighter', 'Retired': 0, 'State': 'Cancelled'}
  2. itemId=B5M | proprietati={'ActiveSince': 1937, 'Country': 'Japan', 'Crew': 3, 'LastBuilt': 0, 'Manufacturer': 'Mitsubishi Heavy Industries', 'Number': 125, 'PrimaryRole': 'Torpedo Bomber', 'Retired': 1945, 'State': 'Retired'}
  3. itemId=Ki-51 | proprietati={'ActiveSince': 1939, 'Country': 'Japan', 'Crew': 2, 'LastBuilt': 1944, 'Manufacturer': 'Mitsubishi Heavy Industries', 'Number': 2385, 'PrimaryRole': 'Ground Attack Aircraft', 'Retired': 1945, 'State': 'Retired'}
  4. itemId=YO-51-Dragonfly | proprietati={'ActiveSince': 0, 'Country': 'United States', 'Crew': 2, 'LastBuilt': 1940, 'Manufacturer': 'Ryan Aeronautical Company', 'Number': 3, 'PrimaryRole': 'Prototype Aircraft', 'Retired': 0, 'State': 'Cancelled'}
  5. itemId=J2M-Raiden | proprietati={'ActiveSince': 1942, 'Country': 'Japan', 'Crew': 1, 'LastBuilt': 1945, 'Manufacturer': 'Mitsubishi Heavy Industries', 'Number': 621, 'PrimaryRole': 'Fighter', 'Retired': 1945, 'State': 'Retired'}
```
