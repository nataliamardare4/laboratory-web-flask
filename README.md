# Lab Web Flask — Secured To-Do List

Applicazione web CRUD per la gestione di attività (**To-Do List**) sviluppata in **Python** e **Flask** con persistenza su **SQLite3**, **Jinja2**, **HTML5/CSS3**, misure di sicurezza applicativa (anti-SQLi, anti-XSS, pattern **PRG** e **HTTP Security Headers** parametrizzati) e test automatici con **`pytest`**.

Web CRUD task-management application (**To-Do List**) built with **Python** and **Flask** using **SQLite3** persistence, **Jinja2**, **HTML5/CSS3**, application security controls (SQLi/XSS mitigation, **PRG** pattern, and parameterized **HTTP Security Headers**), and automated **`pytest`** tests.

---

## Risorse del progetto / Project Resources

* **Repository:** `https://github.com/nataliamardare4/laboratory-web-flask`
* **Presentazione PDF / Project Deck:** [`docs/project-presentation.pdf`](./docs/project-presentation.pdf)
* **Portfolio Web / Web Portfolio:** `https://nataliamardare4.github.io`
* **Licenza / License:** [`LICENSE`](./LICENSE) (MIT License)

---

## Architettura e funzionalità / Architecture & Features

* **Struttura modulare (`app.py`, `config.py`, `db/schema.sql`, `db/database.py`, `templates/`, `static/`, `tests/`):** separazione chiara tra configurazione, accesso al database, rotte HTTP, template e test.
* **Pattern Post / Redirect / Get (PRG):** dopo operazioni di creazione, modifica stato o eliminazione il server risponde con redirect HTTP, evitando il reinvio accidentale del modulo (`POST`) al ricaricamento della pagina.
* **Filtri e priorità:** visualizzazione attività (`all`, `open`, `done`) e gestione priorità con validazione lato server e vincoli `CHECK` su SQLite.
* **Interfaccia dark tech:** layout curato in HTML5 e CSS3 con attenzione alla leggibilità e alla separazione tra struttura e stile.

---

## Sicurezza applicativa / Application Security

| Area / Control | Implementazione / Implementation | Obiettivo / Purpose |
| :--- | :--- | :--- |
| **SQL Injection** | Query SQL parametrizzate con segnaposto `?` in `db/database.py` e vincoli `CHECK` in `db/schema.sql` | Impedire che input malevoli alterino la query o la struttura del database |
| **Cross-Site Scripting (XSS)** | Auto-escaping attivo nei template **Jinja2** e validazione/normalizzazione input in `app.py` | Evitare l'esecuzione di script o markup non attendibile nel browser |
| **HTTP Security Headers** | Dizionario parametrizzato in `config.py` applicato tramite `@app.after_request` | Rafforzare la difesa del browser (`X-Content-Type-Options`, `X-Frame-Options`, `Content-Security-Policy`, `Referrer-Policy`, `Permissions-Policy`) |
| **Flusso PRG** | Redirect dopo `POST` e parametri tipizzati (`<int:task_id>`) | Ridurre errori di stato, input non validi e reinvii duplicati |

---

## Avvio in locale e test / Local Setup & Automated Tests

### 1. Ambiente virtuale e dipendenze / Virtual Environment & Dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pytest
```

### 2. Avvio dell'applicazione / Run the App

```powershell
flask --app app run --debug
```

Poi apri nel browser `http://127.0.0.1:5000/`.

### 3. Suite di test automatici / Automated Tests (`pytest`)

Esegue una suite isolata su database temporaneo per verificare header HTTP, flusso PRG, salvataggio letterale di payload SQLi, escaping HTML contro XSS e gestione di titoli vuoti:

```powershell
python -m pytest -v
```

![Automated Pytest Suite Output](docs/pytest-passed.PNG)

---

## Licenza e Copyright / License & Copyright

* **Copyright:** `© 2026 Natalia Mardare`
* **Licenza / License:** Rilasciato sotto **MIT License** — consulta il file [`LICENSE`](./LICENSE) per i termini completi. / Released under the **MIT License** — see [`LICENSE`](./LICENSE) for full terms.
