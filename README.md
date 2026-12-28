# Task Manager

Manage tasks and deadlines in a Tkinter desktop calendar backed by PostgreSQL.

<p align="center">
  <img src="assets/calendar-si-lista-de-sarcini.png" alt="Calendar and task list" width="720">
</p>

## Setup and usage

Each task has a unique ID so identical titles can be edited independently. Set `PGDATABASE`, `PGUSER`, `PGPASSWORD`, `PGHOST` and `PGPORT` for an existing database. The app creates the `portfolio_tasks` table on first launch.

From the project directory, run these commands in a Python 3.12 virtual environment.

```sh
python -m pip install -r requirements.txt
python main.py
```

## Test status

An insert containing an apostrophe was checked with a simulated interface and PostgreSQL connection.
