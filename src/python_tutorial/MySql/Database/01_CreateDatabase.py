"""
Created on 17.12.2025

@author: GoranAndrejevic
"""

import mysql.connector
from mysql.connector import Error

db_name = "MySqlPythonDB"
connection = None

try:
    # 1. Verbindung zum MySQL-Server herstellen
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        # password="Velesnica1966?", # Passwort für MySQL Server
        password="",  # XAMPP setzt standardmäßig kein Passwort für root
    )

    if connection.is_connected():
        cursorObj = connection.cursor()

        # 2. Zuerst prüfen, ob die Datenbank bereits existiert
        cursorObj.execute("SHOW DATABASES")
        # Alle Datenbanknamen in Kleinbuchstaben speichern (da Windows/XAMPP oft nicht zwischen Groß-/Kleinschreibung unterscheidet)
        existing_databases = [db[0].lower() for db in cursorObj.fetchall()]

        if db_name.lower() in existing_databases:
            print(f"Hinweis: Die Datenbank '{db_name}' existiert bereits. Es wurde nichts neu erstellt.")
        else:
            # 3. Datenbank erstellen (mit IF NOT EXISTS als doppelte Absicherung)
            cursorObj.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
            print(f"Datenbank '{db_name}' wurde erfolgreich erstellt.")

        # 4. Liste aller Datenbanken anzeigen
        cursorObj.execute("SHOW DATABASES")
        databases = cursorObj.fetchall()
        print("\nAktuelle Liste der Datenbanken:")
        for database in databases:
            print(f" - {database[0]}")

        cursorObj.close()

except Error as e:
    # Fängt Fehler ab (z. B. wenn MySQL in XAMPP nicht gestartet wurde)
    print(f"Fehler bei der Verbindung zu MySQL: {e}")

finally:
    # 5. Verbindung immer sauber schließen, auch wenn ein Fehler aufgetreten ist
    if connection is not None and connection.is_connected():
        connection.close()
        print("\nMySQL-Verbindung wurde sicher geschlossen.")

"""
So kannst du dir deine Datenbanken ansehen:

1. Über die Web-Oberfläche phpMyAdmin (Empfohlen):
    • Öffne das XAMPP Control Panel.
    • Klicke auch beim Modul Apache auf Start (damit die Weboberfläche erreichbar ist).
    • Klicke danach bei MySQL auf den Button Admin (oder öffne im Browser http://localhost/phpmyadmin).
    • Auf der linken Seite siehst du jetzt deine neue Datenbank mysqlpythondb und kannst später dort deine Tabellen und Daten anklicken und prüfen.
"""
