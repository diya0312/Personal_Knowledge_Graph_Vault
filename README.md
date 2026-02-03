# Personal Knowledge Graph Vault

## Project Description
Knowledge Graph Vault is a DBMS-based application designed to organize and manage concepts, notes, tasks, and their inter-relationships in a structured manner. The system simulates a knowledge graph using a relational database and demonstrates key DBMS concepts such as normalization, triggers, stored procedures, foreign keys, and complex SQL queries through an interactive graphical user interface. The project uses MySQL as the backend database and Streamlit as the frontend for seamless interaction.


## Tech Stack
- Frontend: Streamlit (Python)
- Backend: MySQL
- Programming Language: Python
- Database Connector: mysql-connector-python


## Features
- Concept creation and management
- Notes and tasks linked to concepts
- Concept-to-concept relationships (knowledge graph)
- User and collaborator management
- Tags and attachments for concepts
- Triggers for automatic updates and cascading actions
- Stored procedures and functions executed through GUI
- CRUD operations via frontend
- Advanced SQL queries for analytics and insights


## DBMS Concepts Implemented
- ER Diagram and relational schema design
- Third Normal Form (3NF) normalization
- Primary and foreign key constraints
- Triggers for data integrity and automation
- Stored procedures and user-defined functions
- CRUD operations
- Complex SQL queries (joins, aggregates, nested queries)


## How to Run the Project (Windows PowerShell)

### Step 1: Clone the Repository
```
git clone <your-github-repository-link>
cd KnowledgeVault/Know
```

### Step 2: Create a Virtual Environment
```
python -m venv env
env\Scripts\activate
```
### Step 3: Install Required Dependencies

```
pip install streamlit mysql-connector-python
```

### Step 4: Setup MySQL Database

Use the KnowledgeVault_d file as the database file and connect it with app.py by updating the necessary credentials in it.

### Step 5: Run the Application
```
python -m streamlit run app.py
```
The application will open automatically in the browser.

## Stored Procedures and Functions

The project includes multiple stored procedures and functions such as:
- Fetching concept details
- Retrieving linked concepts
- Managing task status updates
- Calculating remaining days for tasks
- Generating analytics and summary reports

All procedures and functions are executed through the Streamlit GUI.

## GUI Overview

- Sidebar-based navigation
- Forms for creating, updating, and deleting data
- Buttons to execute stored procedures
- Real-time updates reflecting trigger execution
- Tabular display of query results
