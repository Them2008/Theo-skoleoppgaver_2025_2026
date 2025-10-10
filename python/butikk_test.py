import sqlite3
from datetime import date


databasekobling = sqlite3.connect("butikk.db")
cursor = databasekobling.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


cursor.execute("""
CREATE TABLE IF NOT EXISTS inventar(
id INTEGER PRIMARY KEY AUTOINCREMENT,
navn TEXT NOT NULL,
pris REAL NOT NULL,
antall INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS salg(
id INTEGER PRIMARY KEY AUTOINCREMENT,
vare_id INTEGER,
antall INTEGER,
dato TEXT,
FOREIGN KEY (vare_id) REFERENCES inventar(id)
)
""")

def visehelelager():
    cursor.execute("SELECT * FROM inventar")
    rader = cursor.fetchall()
    for i in rader:
        print(i)
    databasekobling.commit()

def legg_til_vare():
#her skal jeg skrive:
    navn = input("skriv inn tittel: ")
    pris = int(input("skriv pris: "))
    antall = input("skriv inn antall: ")
    cursor.execute("INSERT INTO inventar (navn, pris, antall) VALUES (?,?,?)", (navn, pris, antall ))
    databasekobling.commit()
  

def trekke_fra_lager():
    slettes = input("skriv inn ID til boken som skal trekkes fra: ")
    cursor.execute("SELECT * FROM inventar WHERE id=?", (int(slettes),))
    rader = cursor.fetchone()
    id, navn, pris, antall = rader

    #Hvor mange har du? Variabelen antall. 
    print(id, navn, pris, antall)

    #Hvor mange vil du trekke fra?
    antallverdi = int(input("skriv hvor mange du vil kjøpe: "))

    #Hvor mange har vi igjen etter at det er trukket fra?
    antall_varer_igjen = antall - antallverdi

    cursor.execute("UPDATE inventar SET antall=? WHERE id=?", (antall_varer_igjen, id))
    databasekobling.commit()

# Oppgave Legg til Vare

inn = ""
while inn != "q":
    print("""
MENY
1. legg til vare
2. slett vare
3. viss butikk
q Avslutt
    """)

    inn = input(": ")
    if inn == "1":
        legg_til_vare()
    elif inn == "3":
        visehelelager()
    elif inn == "2":
        trekke_fra_lager()

# Oppgave 2 - Vise hele lager





