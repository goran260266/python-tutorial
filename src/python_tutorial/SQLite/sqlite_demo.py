import sqlite3
import datetime

# 1. Modulschnittstelle und Konstanten abfragen
print(f"API-Level: {sqlite3.apilevel}")          # "2.0"
print(f"Thread-Safety: {sqlite3.threadsafety}")  # z. B. 3
print(f"Paramstyle: {sqlite3.paramstyle}")       # "qmark" (Platzhalter: '?')

# 2. Verbindungsaufbau (Connection-Objekt erstellen)
# ':memory:' erstellt eine temporäre Datenbank im Arbeitsspeicher
conn = sqlite3.connect(":memory:")

print(f"isolation level: {conn.isolation_level!r}")

try:
    # 3. Cursor-Objekt über die Connection erzeugen
    cursor = conn.cursor()

    # Tabelle anlegen
    cursor.execute("""
        CREATE TABLE mitarbeiter (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            eintrittsdatum DATE,
            profilbild BLOB
        )
    """)

    # 4. Datentyp-Konstruktoren verwenden (Date und Binary)
    datum = sqlite3.Date(2026, 11, 30)
    bild_daten = sqlite3.Binary(b"\x89PNG\r\n\x1a\n")

    # Einzelnen Datensatz einfügen (mit '?' entsprechend paramstyle='qmark')
    cursor.execute(
        "INSERT INTO mitarbeiter (name, eintrittsdatum, profilbild) VALUES (?, ?, ?)",
        ("Anna Schmidt", datum, bild_daten)
    )

    # Mehrere Datensätze gleichzeitig einfügen (executemany)
    weitere_daten = [
        ("Max Müller", sqlite3.Date(2025, 5, 15), None),
        ("Lisa Weber", datetime.date(2024, 1, 10), None)
    ]
    cursor.executemany(
        "INSERT INTO mitarbeiter (name, eintrittsdatum, profilbild) VALUES (?, ?, ?)",
        weitere_daten
    )

    # Transaktion bestätigen (Änderungen dauerhaft speichern)
    conn.commit()
    print(f"Eingefügte Zeilen (letzter Befehl): {cursor.rowcount}")

    # Daten abfragen und Metadaten (description) auslesen
    cursor.execute("SELECT id, name, eintrittsdatum FROM mitarbeiter")
    spaltennamen = [spalte[0] for spalte in cursor.description]
    print("Spalten:", spaltennamen)

    # Ergebnisse abrufen (fetchone / fetchall)
    erster_datensatz = cursor.fetchone()
    print("Erster Treffer (fetchone):", erster_datensatz)

    restliche_datensaetze = cursor.fetchall()
    print("Restliche Treffer (fetchall):", restliche_datensaetze)

    # 5. Fehlerbehandlung provozieren (IntegrityError durch Verletzung von NOT NULL)
    cursor.execute("INSERT INTO mitarbeiter (name) VALUES (?)", (None,))

except sqlite3.IntegrityError as e:
    print(f"\nDatenbank-Integritätsfehler abgefangen: {e}")
    # Transaktion bei Fehler zurückrollen
    conn.rollback()

except sqlite3.Error as e:
    print(f"\nAllgemeiner PEP-249-Datenbankfehler: {e}")
    conn.rollback()

finally:
    # 6. Cursor und Verbindung sauber schließen
    cursor.close()
    conn.close()
