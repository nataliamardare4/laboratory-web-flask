# Lab Web Flask — Secured Todo List

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite3](https://img.shields.io/badge/SQLite3-Parameterized%20SQL-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-HTML5%20%2F%20CSS3-F05138?style=flat-square)
![Security](https://img.shields.io/badge/Security-Anti--SQLi%20%7C%20Anti--XSS%20%7C%20Headers-10B981?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-38BDF8?style=flat-square)

> **Tags:** `python` `flask` `sqlite3` `jinja2` `html5` `css3` `web-security` `sql-injection-prevention` `xss-prevention` `http-headers` `todo-list` `portfolio-project`

## Collegamenti / Links

- **Repository GitHub:** [https://github.com/nataliamardare4/laboratory-web-flask](https://github.com/nataliamardare4/laboratory-web-flask)
- **Presentazione del progetto (PDF) / Project Presentation (PDF):** [docs/project-presentation.pdf](./docs/project-presentation.pdf)

---

## Descrizione (Italiano)

**Lab Web Flask** è un'applicazione web **To-Do List** sviluppata in **Python** e **Flask** con persistenza su **SQLite3**, **Jinja2**, **HTML5** e un foglio di stile **CSS tech** scuro con accenti ciano e indaco.

Il progetto unisce funzionalità applicative complete — creazione, completamento, filtraggio per stato ed eliminazione dei task tramite pattern *Post/Redirect/Get* — a misure concrete di sicurezza web:

- **Prevenzione SQL Injection:** tutte le query verso SQLite3 utilizzano segnaposto parametrizzati (`?`) e tuple di parametri vincolati, evitando qualsiasi concatenazione di stringhe e affiancando vincoli `CHECK` a livello di schema.
- **Prevenzione XSS (Cross-Site Scripting):** rendering affidato ai template Jinja2 con auto-escaping attivo, assenza di filtri `| safe` su input utente, normalizzazione e limite di lunghezza lato server, oltre a whitelist su priorità e filtri.
- **Response Headers HTTP parametrizzati:** configurazione centralizzata in `config.py` e applicata a ogni risposta tramite `@app.after_request` (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, `Content-Security-Policy`).

---

## Description (English)

**Lab Web Flask** is a **To-Do List** web application built with **Python** and **Flask**, backed by **SQLite3**, **Jinja2**, **HTML5**, and a dark **tech-styled CSS** theme with cyan and indigo accents.

The project combines full task workflow management — task creation, status toggling, status filtering, and deletion via the *Post/Redirect/Get* pattern — with practical application security controls:

- **SQL Injection Prevention:** all SQLite3 queries rely on parameterized `?` placeholders and bound parameter tuples rather than string concatenation, reinforced by `CHECK` constraints in the database schema.
- **XSS (Cross-Site Scripting) Prevention:** Jinja2 auto-escaping remains enabled on templates without `| safe` on user input, paired with server-side whitespace normalization, length limits, and allowlisted priorities and filters.
- **Parameterized HTTP Response Headers:** security headers are defined centrally in `config.py` and attached to every response via `@app.after_request` (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, `Content-Security-Policy`).

---

## Struttura del progetto / Project Structure

```text
lab_web_flask/
├── app.py                  # Application factory, routes (PRG), validation & after_request headers
├── config.py               # Centralized configuration & parameterized SECURITY_HEADERS
├── requirements.txt        # Python dependencies (Flask)
├── db/
│   ├── schema.sql          # SQLite3 table definition & CHECK constraints
│   └── database.py         # Connection lifecycle & parameterized SQL queries (?, ?)
├── templates/
│   ├── base.html           # Base HTML5 layout
│   └── index.html          # Jinja2 template with auto-escaping enabled
└── static/
    └── style.css           # Tech-styled dark UI stylesheet

## Licenza e Copyright / License & Copyright

- **Copyright:** `© 2026 Natalia Mardare`
- **Licenza / License:** Distribuito sotto **Licenza MIT** — consulta il file [LICENSE](./LICENSE) per i dettagli completi. / Released under the **MIT License** — see the [LICENSE](./LICENSE) file for full details.