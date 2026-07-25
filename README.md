# Mini-Prozess-Tracker

Eine kleine Webanwendung zur Verwaltung von Aufgaben eines Prozesses, gebaut mit Python (Streamlit) und SQLite.

## Wie startet man die Anwendung?

1. Python installieren (falls noch nicht vorhanden).
2. Abhängigkeit installieren:
   ```
   pip install streamlit
   ```
3. Im Projektordner ausführen:
   ```
   streamlit run app.py
   ```
4. Der Browser öffnet sich automatisch (unter `http://localhost:8501`).

Die Daten werden in einer lokalen Datei `tasks.db` (SQLite) gespeichert und bleiben auch nach einem Neustart der Anwendung erhalten.

## Entscheidungen

Ich habe Python mit Streamlit gewählt. Damit habe ich schon Erfahrung, zum Beispiel aus einem eigenen RAG-Projekt. Für die Datenspeicherung nutze ich SQLite. Das braucht keine extra Installation und speichert alles in einer einzigen Datei. Die Logik ist einfach aufgebaut, und zwar vier kleine Funktionen für die Datenbank (Tabelle anlegen, Aufgabe hinzufügen, Aufgaben lesen, Status ändern). Der Rest ist die Streamlit-Oberfläche. Der Status-Ablauf (offen -> in Arbeit -> erledigt) ist über eine einfache Zuordnung geregelt, die den nächsten Status zeigt.

## KI-Einsatz

Ich habe mir den Ablauf der Anwendung (Anlegen, Anzeigen, Status ändern, Speichern) zuerst selbst überlegt. Für die SQLite-Anbindung habe ich KI genutzt und ihr meine Logik erklärt. Danach habe ich mir jeden Teil des Codes erklären lassen, damit ich ihn im Gespräch sicher erläutern kann. KI ist für mich ein Werkzeug für schnelleren, sauberen Code. Verständnis und Entscheidungen liegen bei mir.