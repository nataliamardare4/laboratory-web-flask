# Lab Web Flask — Secured Todo List

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite3](https://img.shields.io/badge/SQLite3-Parameterized%20SQL-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-HTML5%20%2F%20CSS3-F05138?style=flat-square)
![Security](https://img.shields.io/badge/Security-Anti--SQLi%20%7C%20Anti--XSS%20%7C%20Headers-10B981?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-38BDF8?style=flat-square)

> **Tags:** python lask sqlite3 jinja2 html5 css3 web-security sql-injection-prevention xss-prevention http-headers 	todo-list portfolio-project",
  ",
  

- **Repository GitHub:** [https://github.com/nataliamardare4/laboratory-web-flask](https://github.com/nataliamardare4/laboratory-web-flask)
- **Presentazione PDF del progetto / Project PDF Presentation:** [docs/project-presentation.pdf](./docs/project-presentation.pdf)

---

## Descrizione dettagliata (Italiano)

**Lab Web Flask** è un'applicazione web **To-Do List** sviluppata in **Python** e **Flask** con persistenza su **SQLite3**, **Jinja2**, **HTML5** e un **CSS tech** scuro con accenti ciano/indaco.
Il progetto nasce sia come laboratorio pratico sia come pezzo di portfolio per mostrare non solo le funzionalità CRUD essenziali (creazione, completamento, filtro per stato e rimozione dei task tramite pattern *Post/Redirect/Get*), ma anche l'attenzione alla sicurezza applicativa:
- **Prevenzione SQL Injection:** tutte le query verso SQLite3 usano segnaposto parametrizzati (?) e tuple di parametri, senza concatenazione di stringhe.
- **Prevenzione XSS (Cross-Site Scripting):** rendering tramite template Jinja2 con auto-escaping attivo, validazione e normalizzazione degli input lato server e whitelist di priorità/filtri.
- **Response Headers parametrizzati:** configurazione centralizzata in config.py applicata a ogni risposta tramite @app.after_request (X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy, Content-Security-Policy).

---

## Detailed Description (English)

**Lab Web Flask** is a **To-Do List** web application built with **Python** and **Flask**, backed by **SQLite3**, **Jinja2**, **HTML5**, and a dark **tech-styled CSS** theme with cyan/indigo accents.
Designed both as a hands-on lab and as a portfolio project, it pairs core task management features (creating tasks, toggling completion, filtering by status, and deleting tasks via *Post/Redirect/Get*) with practical web security safeguards:
- **SQL Injection Prevention:** all SQLite3 queries use parameterized ? placeholders and bound parameter tuples instead of string concatenation.
- **XSS (Cross-Site Scripting) Prevention:** Jinja2 template auto-escaping is preserved, paired with server-side input validation/normalization and allowlisted priorities and filters.
- **Parameterized Response Headers:** security headers are centralized in config.py and injected on every response via @app.after_request (X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy, Content-Security-Policy).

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

    
