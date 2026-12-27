# Mini Process Tracker

A small web application for managing tasks within a process, built with Python (Streamlit) and SQLite.

## How to Run the Application

1. Install Python (if it is not already installed).
2. Install the required dependency:
   ```bash
   pip install streamlit
   ```
3. Run the following command in the project directory:
   ```bash
   streamlit run app.py
   ```
4. The application will automatically open in your browser at `http://localhost:8501`.

The data is stored in a local SQLite database file called `tasks.db` and remains available even after restarting the application.

## Design Decisions

I chose Python with Streamlit because I already have experience working with it, for example through my own RAG project.For data storage, I used SQLite because it requires no separate installation and stores everything in a single file.
The application logic is kept simple and is organised into four small database functions: creating the table, adding tasks, retrieving tasks, and updating task statuses.

The rest of the application consists of the Streamlit user interface. The status workflow (Open → In Progress → Completed) is implemented using a simple mapping that determines the next status.

## Use of AI

I first designed the application's workflow myself, including task creation, displaying tasks, changing their status, and saving the data.

I then used AI assistance for the SQLite integration, explaining my planned application logic so that the database implementation would follow my design.
