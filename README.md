# Text To SQL Query Generator 🗄️

A Streamlit web app that converts plain English questions into SQL queries using **Groq's LLaMA 3.3 70B** model and fetches results from a SQLite database.

## 📸 Screenshots

### Query: How many students are present in the database?

![Output 1](screenshots/output1.png)

### Query: Show all Data Science students

![Output 2](screenshots/output2.png)

### Query: Show average marks for each class

![Output 3](screenshots/output3.png)

### Complex Queries Output (VS Code Terminal)

![Output 4](screenshots/output4.png)

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq API (LLaMA 3.3 70B)
- SQLite

## ⚙️ Setup Instructions

1. **Clone the repository**

```bash
   git clone https://github.com/Anushka-Nawale/Text-To-SQL.git
   cd Text-To-SQL
```

2. **Install dependencies**

```bash
   pip install -r requirements.txt
```

3. **Create your `.env` file**

```
   GROQ_API_KEY="your_groq_api_key_here"
```

Get your free API key at: https://console.groq.com

4. **Create the database**

```bash
   python sql.py
```

5. **Run the app**

```bash
   streamlit run app.py
```

## 💡 Example Queries You Can Ask

| Query                                | What it does         |
| ------------------------------------ | -------------------- |
| How many students are present?       | COUNT of all records |
| Show all Data Science students       | Filter by class      |
| Who scored more than 80 marks?       | Filter by marks      |
| Show average marks for each class    | GROUP BY with AVG    |
| Which student has the highest marks? | ORDER BY with LIMIT  |
| List all students in section A       | Filter by section    |

## 🧠 How It Works

1. User types a question in plain English
2. Groq's LLaMA 3.3 70B converts it into a SQL query
3. The SQL query runs on the local SQLite database
4. Results are displayed on the Streamlit interface

## 📁 Project Structure

```
Text-To-SQL/
├── app.py              # Main Streamlit app
├── sql.py              # Database creation script
├── requirements.txt    # Dependencies
├── .gitignore          # Files to ignore
├── README.md           # Project documentation
└── screenshots/        # App screenshots
    ├── output1.png     # Basic COUNT query
    ├── output2.png     # Filter by class
    ├── output3.png     # Average marks by class
    └── output4.png     # VS Code terminal output
```

## ⚠️ Note

- The `.env` file is not uploaded for security. Create your own with your Groq API key.
- Run `sql.py` first to generate the `student.db` database before running the app.
