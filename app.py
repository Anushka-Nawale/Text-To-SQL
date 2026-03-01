from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
from groq import Groq

# Configure Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Function to get response from Groq
def get_gemini_response(question, prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": prompt[0]},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

# Function to retrieve query from database
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows

# Define your prompt
prompt = [
    """
    You are an expert in converting English questions to SQL query!
    The SQL table has the name STUDENT and has the following columns - NAME, CLASS, 
    SECTION and MARKS.

    For example:
    Example 1 - How many entries of records are present?
    SQL: SELECT COUNT(*) FROM STUDENT;

    Example 2 - Tell me all the students studying in Data Science class?
    SQL: SELECT * FROM STUDENT where CLASS="Data Science";

    Important: Return ONLY the raw SQL query with no explanation, no ```  and no word 'sql' in output.
    """
]

# Streamlit App
st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App To Retrieve SQL Data")

question = st.text_input("Input: ", key="input")
submit = st.button("Ask the question")

if submit:
    response = get_gemini_response(question, prompt)
    print(response)
    response = read_sql_query(response, "student.db")
    st.subheader("The Response is")
    for row in response:
        print(row)
        st.header(str(row))