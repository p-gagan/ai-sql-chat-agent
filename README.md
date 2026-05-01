# 🤖 AI SQL Chat Agent

An **AI-powered conversational application** that allows users to interact with SQL databases using natural language.  
Instead of writing SQL queries manually, users can simply ask questions and the system generates and executes queries intelligently.

---

## 🚀 Features

- 💬 Chat with databases using natural language  
- 🧠 Converts user queries → SQL automatically  
- 🗄️ Supports SQLite and MySQL  
- 🔍 Retrieves accurate results in real-time  
- ⚡ Fast responses using Groq LLM  
- 🔒 Read-only safe queries (no data modification)  
- 🖥️ Interactive Streamlit interface  

---

## 🧠 Tech Stack

- Python  
- LangChain (Agents & Toolkits)  
- Groq LLM  
- SQLAlchemy  
- SQLite / MySQL  
- Streamlit  

---

## 📂 Project Structure

```
├── app.py
├── sqlite.py
├── students.db
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/ai-sql-chat-agent.git
cd ai-sql-chat-agent
```

---

### 2. Create Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate environment:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add Environment Variables

Create a `.env` file and add:

```bash
GROQ_API_KEY=your_groq_api_key
```

---

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 🔍 How It Works

1. Connect to a database (SQLite or MySQL)  
2. User enters a natural language query  
3. LangChain Agent analyzes the request  
4. Generates appropriate SQL query  
5. Executes query safely (read-only)  
6. Returns results in conversational format  

---

## 💡 Example Queries

- "Show all students"  
- "Which student has highest marks?"  
- "List students from AI class"  
- "Top 3 students by marks"  

---

## 🔐 Safety Features

- Read-only database access  
- Prevents INSERT, UPDATE, DELETE operations  
- Query validation before execution  

---

## 🎯 Use Cases

- Data analysis without SQL knowledge  
- Business intelligence dashboards  
- Educational tools  
- Database exploration tools  

---

## 🔮 Future Improvements

- Add support for PostgreSQL  
- Improve UI/UX  
- Add authentication  
- Deploy on cloud (AWS / Streamlit Cloud)  
- Add visualization (charts & graphs)  

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository  
2. Create a new branch  
3. Commit your changes  
4. Submit a Pull Request  

---

## 📜 License

This project is open-source. Add your preferred license here.

---

## 🌟 Acknowledgements

- LangChain  
- Groq  
- Streamlit  
