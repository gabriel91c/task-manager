# Task Manager

Am construit o aplicație desktop pentru sarcini și termene, cu calendar Tkinter și stocare în PostgreSQL.

<p align="center">
  <img src="assets/calendar-si-lista-de-sarcini.png" alt="Interfață cu calendar și sarcini" width="720">
</p>

## Configurare și utilizare

Fiecare sarcină are un ID propriu, astfel încât două titluri identice pot fi actualizate separat. Configurează `PGDATABASE`, `PGUSER`, `PGPASSWORD`, `PGHOST` și `PGPORT` pentru o bază PostgreSQL existentă. Tabelul `portfolio_tasks` se creează automat la prima rulare.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python main.py
```

## Verificare

Inserare cu apostrof verificată cu interfața și conexiunea PostgreSQL simulate.
