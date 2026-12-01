"""
Created on 17.12.2025

@author: GoranAndrejevic
"""

import mysql.connector
from mysql.connector import Error

table_name = "tutorials_tbl"
conn = None

try:
    # 1. Verbindung zur spezifischen Datenbank herstellen
    conn = mysql.connector.connect(
        user="root", 
        password="", 
        host="localhost", 
        database="MySqlPythonDB"
    )

    if conn.is_connected():
        cursor = conn.cursor()

        # 2. Prüfen, ob die Tabelle in dieser Datenbank bereits existiert
        cursor.execute("SHOW TABLES")
        # Alle Tabellennamen in Kleinbuchstaben auslesen (für Windows/XAMPP-Sicherheit)
        existing_tables = [table[0].lower() for table in cursor.fetchall()]

        if table_name.lower() in existing_tables:
            print(f"Hinweis: Die Tabelle '{table_name}' existiert bereits. Es wurde nichts neu erstellt.")
        else:
            # 3. Tabelle erstellen (mit IF NOT EXISTS als zusätzliche Absicherung)
            sql = f"""CREATE TABLE IF NOT EXISTS {table_name} (
               tutorial_id INT NOT NULL AUTO_INCREMENT,
               tutorial_title VARCHAR(100) NOT NULL,
               tutorial_author VARCHAR(40) NOT NULL,
               submission_date DATE,
               PRIMARY KEY ( tutorial_id )
            )"""
            cursor.execute(sql)
            print(f"Die Tabelle '{table_name}' wurde erfolgreich erstellt!")

        cursor.close()

except Error as e:
    # Fängt Fehler ab (z. B. XAMPP MySQL nicht gestartet oder Datenbank existiert nicht)
    print(f"Datenbankfehler aufgetreten: {e}")

finally:
    # 4. Verbindung immer sauber schließen, auch wenn ein Fehler passiert ist
    if conn is not None and conn.is_connected():
        conn.close()
        print("MySQL-Verbindung wurde sicher geschlossen.")
