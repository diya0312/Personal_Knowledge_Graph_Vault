import mysql.connector
import streamlit as st

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='',  # your MySQL username
            password='',  # replace with your actual MySQL password
            database='KnowledgeVault'
        )
        return conn
    except mysql.connector.Error as e:
        st.error(f"Database connection failed: {e}")
        return None
