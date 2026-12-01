"""
Created on 22.12.2025

@author: GoranAndrejevic
"""

import mysql.connector
from mysql.connector import Error

db_name = "MySqlPythonDB"
table_name = "tutorials_tbl"
column_to_add = "tutorial_price"

# Alle einzufügenden Daten sauber in einer Liste zusammenfassen
tutorial_data = [
    (1, "Learn PHP", "John Paul", "2023-03-28"),
    (2, "Learn MySQL", "Abdul S", "2023-03-28"),
    (3, "JAVA Tutorial", "Sanjay", "2007-05-06"),
    (4, "Python Tutorial", "Sasha Lee", "2016-09-04"),
    (5, "Hadoop Tutorial", "Chris Welsh", "2023-03-28"),
    (6, "R Tutorial", "Vaishnav", "2011-11-04"),
]

connection = None
cursorObj = None

try:
    # 1. Verbindung zur Datenbank herstellen (Passwort bei Bedarf für XAMPP auf "" ändern)
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database=db_name
    )

    if connection.is_connected():
        cursorObj = connection.cursor()

        # 2. Prüfen, ob die Tabelle überhaupt existiert
        cursorObj.execute("SHOW TABLES")
        existing_tables = [table[0].lower() for table in cursorObj.fetchall()]

        if table_name.lower() not in existing_tables:
            print(f"Abbruch: Die Tabelle '{table_name}' existiert nicht in '{db_name}'. Bitte erst erstellen!")
        else:
            # 3. Bestehende Spalten der Tabelle auslesen
            cursorObj.execute(f"DESCRIBE {table_name}")
            columns_info = cursorObj.fetchall()
            existing_columns = [col[0].lower() for col in columns_info]

            # Prüfen, ob alle benötigten Basis-Spalten vorhanden sind
            required_columns = {"tutorial_id", "tutorial_title", "tutorial_author", "submission_date"}
            if not required_columns.issubset(set(existing_columns)):
                print(f"Abbruch: Der Tabelle '{table_name}' fehlen erforderliche Spalten.")
            else:
                # 4. Tabelle leeren und Daten sicher mit expliziten Spaltennamen einfügen
                cursorObj.execute(f"TRUNCATE TABLE {table_name}")
                
                insert_query = f"""
                    INSERT INTO {table_name} 
                    (tutorial_id, tutorial_title, tutorial_author, submission_date) 
                    VALUES (%s, %s, %s, %s)
                """
                cursorObj.executemany(insert_query, tutorial_data)
                connection.commit()
                print(f"{cursorObj.rowcount} Zeilen erfolgreich in '{table_name}' eingefügt.")

                # 5. Tabellenstruktur ausgeben
                print(f"\nAktuelle Struktur von '{table_name}':")
                for column in columns_info:
                    print(
                        f"Column Name: {column[0]}, Type: {column[1]}, Null: {column[2]}, "
                        f"Key: {column[3]}, Default: {column[4]}, Extra: {column[5]}"
                    )

                # 6. Neue Spalte nur hinzufügen, wenn sie noch NICHT existiert
                if column_to_add.lower() in existing_columns:
                    print(f"\nHinweis: Die Spalte '{column_to_add}' existiert bereits in '{table_name}'.")
                else:
                    add_column_query = f"ALTER TABLE {table_name} ADD COLUMN {column_to_add} INT"
                    cursorObj.execute(add_column_query)
                    connection.commit()
                    print(f"\nSpalte '{column_to_add}' wurde erfolgreich zu '{table_name}' hinzugefügt.")

except Error as e:
    # Falls ein Fehler beim Einfügen auftritt, Änderungen rückgängig machen
    if connection is not None and connection.is_connected():
        connection.rollback()
    print(f"Datenbankfehler aufgetreten: {e}")

finally:
    # 7. Cursor und Verbindung immer sauber schließen
    if cursorObj is not None:
        cursorObj.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print("MySQL-Verbindung wurde sicher geschlossen.")
