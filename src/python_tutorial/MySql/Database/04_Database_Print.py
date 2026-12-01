"""
Created on 27.11.2026

@author: GoranAndrejevic
"""

import mysql.connector
from mysql.connector import Error

db_name = "MySqlPythonDB"
table_name = "tutorials_tbl"

connection = None
cursor = None

try:
    # 1. Verbindung zur Datenbank herstellen (Passwort bei Bedarf für XAMPP auf "" ändern)
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database=db_name
    )

    if connection.is_connected():
        cursor = connection.cursor()

        # 2. Prüfen, ob die Tabelle existiert
        cursor.execute("SHOW TABLES")
        existing_tables = [table[0].lower() for table in cursor.fetchall()]

        if table_name.lower() not in existing_tables:
            print(f"Abbruch: Die Tabelle '{table_name}' existiert nicht in '{db_name}'.")
        else:
            # 3. Alle Daten aus der Tabelle abrufen
            cursor.execute(f"SELECT * FROM {table_name}")
            rows = cursor.fetchall()

            # Spaltennamen dynamisch aus dem Cursor auslesen
            column_names = [desc[0] for desc in cursor.description]

            if not rows:
                print(f"Hinweis: Die Tabelle '{table_name}' ist aktuell leer.")
            else:
                print(f"\nInhalt der Tabelle '{table_name}' ({len(rows)} Datensätze):\n")
                
                # 4. Formatierte Tabellen-Ausgabe in der Konsole
                # Spaltenbreiten für eine saubere Ausrichtung berechnen
                col_widths = [
                    max(len(str(col)), max(len(str(row[i])) for row in rows))
                    for i, col in enumerate(column_names)
                ]

                # Kopfzeile & Trennlinie drucken
                header = " | ".join(f"{col:<{col_widths[i]}}" for i, col in enumerate(column_names))
                separator = "-+-".join("-" * width for width in col_widths)
                print(header)
                print(separator)

                # Datenzeilen drucken
                for row in rows:
                    line = " | ".join(f"{str(val):<{col_widths[i]}}" for i, val in enumerate(row))
                    print(line)

except Error as e:
    print(f"Datenbankfehler aufgetreten: {e}")

finally:
    # 5. Cursor und Verbindung immer sauber schließen
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print("\nMySQL-Verbindung wurde sicher geschlossen.")
