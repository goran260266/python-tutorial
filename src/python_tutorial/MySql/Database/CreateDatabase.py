"""
Created on 17.12.2025

@author: GoranAndrejevic
"""

import mysql.connector

# creating the connection object
connection = mysql.connector.connect(
    host="localhost", 
    user="root", 
    #password="Velesnica1966?" password für MySQL Server
    password="", # XAMPP standardmäßig kein Passwort für root setzt:
)
# creating cursor object
cursorObj = connection.cursor()
# creating the database
cursorObj.execute("CREATE DATABASE MySqlPythonDB")
print("Database Created Successfully")
# disconnecting from server
# Show databases
cursorObj.execute("SHOW DATABASES")
# Fetch all the databases
databases = cursorObj.fetchall()
# Printing the list of databases
print("The list of databases are: ")
for database in databases:
    print(database[0])
# Disconnecting from server
connection.close()

"""

So kannst du dir deine Datenbanken ansehen:

1. Über die Web-Oberfläche phpMyAdmin (Empfohlen):
	• Öffne das XAMPP Control Panel.
	• Klicke auch beim Modul Apache auf Start (damit die Weboberfläche erreichbar ist).
	• Klicke danach bei MySQL auf den Button Admin (oder öffne im Browser http://localhost/phpmyadmin).
	• Auf der linken Seite siehst du jetzt deine neue Datenbank mysqlpythondb und kannst später dort deine Tabellen und Daten anklicken und prüfen.

"""
