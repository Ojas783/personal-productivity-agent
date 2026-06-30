# 📋 Personal Productivity Agent

An AI-powered task management application that helps users organize daily tasks, track productivity, and receive intelligent AI-generated insights.

---

## 🚀 Features

### 👤 User Management
- Create User

### 📋 Task Management
- Add Task
- View Tasks
- Complete Task
- Delete Task

### 📊 Dashboard
- Total Tasks
- Pending Tasks
- Completed Tasks

### 🤖 AI Productivity Assistant
- End of Day Summary
- Tomorrow Planner
- Productivity Tips

---

## 🛠 Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI

### Database
- SQLite
- SQLAlchemy ORM

### AI
- Groq API
- Llama 3.3 70B Versatile

---

## 📁 Project Structure

```
Personal-Productivity-Agent/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   └── ai_service.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Ojas783/personal-productivity-agent.git
```

Move into the project

```bash
cd personal-productivity-agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

---

## ▶️ Run Backend

```bash
uvicorn app.main:app --reload
```

Backend API:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Run Frontend

```bash
streamlit run frontend/app.py
```

---

## 🧠 AI Features

The project uses the Groq API with the Llama model to provide:

- End of Day Summary
- Tomorrow Planner
- Personalized Productivity Tips

The AI analyzes the user's current tasks and generates helpful suggestions.

---

## 🗄 Database

Database: SQLite

ORM: SQLAlchemy

Models:

- User
- Task

---

## 🔮 Future Improvements

- User Authentication
- Email Reminders
- Calendar Integration
- Task Deadlines
- Charts & Analytics
- Mobile Application
- Team Collaboration

---

## 👨‍💻 Author

**Ojas Paynaik**

Capstone Project