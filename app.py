import streamlit as st
import sqlite3

DB_FILE = "tasks.db"

def get_connection():
    return sqlite3.connect(DB_FILE, check_same_thread=False)

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL DEFAULT 'offen'
        )
    """)
    conn.commit()
    conn.close()

def add_task(title, description):
    conn = get_connection()

    # ?ist nutzt, um SQL-Injection zu verhindern

    conn.execute(
        "INSERT INTO tasks (title, description, status) VALUES (?, ?, 'offen')",
        (title, description)
    )
    conn.commit()
    conn.close()

def get_tasks():
    conn = get_connection()
    rows = conn.execute("SELECT id, title, description, status FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
    return rows

def update_status(task_id, new_status):
    conn = get_connection()
    conn.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, task_id))
    conn.commit()
    conn.close()

init_db()
st.title("Mini-Prozess-Tracker")

with st.form("new_task_form", clear_on_submit=True):
    st.subheader("Neue Aufgabe anlegen")
    title = st.text_input("Titel")
    description = st.text_area("Beschreibung")
    submitted = st.form_submit_button("Anlegen")
    if submitted:
        if title.strip():
            add_task(title, description)
            st.success(f"Aufgabe '{title}' angelegt.")
        else:
            st.error("Titel darf nicht leer sein.")

st.divider()
st.subheader("Aufgabenliste")

STATUS_FLOW = {
    "offen": "in Arbeit",
    "in Arbeit": "erledigt",
    "erledigt": None
}

tasks = get_tasks()
if not tasks:
    st.info("Noch keine Aufgaben vorhanden.")
else:
    for task_id, t_title, t_desc, t_status in tasks:
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.markdown(f"**{t_title}**  \n{t_desc}")
        with col2:
            st.write(f"Status: `{t_status}`")
        with col3:
            next_status = STATUS_FLOW[t_status]
            if next_status:
                if st.button(f"→ {next_status}", key=f"btn_{task_id}"):
                    update_status(task_id, next_status)
                    st.rerun()