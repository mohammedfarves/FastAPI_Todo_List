✅ FastAPI Todo List App

A simple **Todo List web app** built using **FastAPI (Python)** for the backend and **HTML, CSS, and JavaScript** for the frontend.

This project demonstrates how to build, connect, and deploy a full-stack CRUD application with a PostgreSQL database hosted on **Render**.

---

## 🚀 Features

- ✨ Add new todos  
- 📖 View all existing todos  
- 📝 Edit existing todos  
- ❌ Delete todos  
- 🔍 Search todo by ID  
- 🗄️ Connected to PostgreSQL using SQLAlchemy  
- 🌐 Fully deployed on Render (Backend + Frontend)

---

## 🛠️ Tech Stack

### **Backend**
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Pydantic](https://docs.pydantic.dev/)
- [Uvicorn](https://www.uvicorn.org/)
- [PostgreSQL (Render Cloud Database)](https://render.com/docs/databases)

### **Frontend**
- HTML5  
- CSS3 (Custom styled to look like a mobile app)  
- Vanilla JavaScript (Fetch API to call backend endpoints)

---

## 📁 Project Structure

```

FastAPI_Todo_List/
│
├── main.py                # FastAPI main app file
├── models.py              # SQLAlchemy database models
├── schemas.py             # Pydantic schemas for validation
├── database.py            # Database connection setup
├── static/                # Frontend folder
│   ├── index.html inline css,js         # Main frontend UI,
│                                        # App styling,
│                                        # JS for CRUD operations.
├── requirements.txt       # Python dependencies
└── README.md              # Documentation (this file)

````

---

## ⚙️ Setup Instructions (Local Development)

1. **Clone the repository**
   ```bash
   git clone https://github.com/mohammedfarves/FastAPI_Todo_List.git
   cd FastAPI_Todo_List
````

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate   # on Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Setup your database**

   * Use PostgreSQL (local or Render)
   * Add your DB URL in `.env`:

     ```
     DATABASE_URL=postgresql://username:password@host:port/dbname
     ```

5. **Run the server**

   ```bash
   uvicorn main:app --reload
   ```

   App runs on → [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🌍 Deployment on Render

### 1️⃣ Backend

* Create a new **Render Web Service**
* Connect your GitHub repo
* Use this as the **Start Command**:

  ```
  uvicorn main:app --host 0.0.0.0 --port 10000
  ```
* Add Environment Variable:

  ```
  DATABASE_URL = your_render_postgresql_connection_url
  ```

### 2️⃣ Frontend

* Create a **Render Static Site**
* Set **Publish Directory** to:

  ```
  static
  ```
* Deploy your HTML/CSS/JS frontend

---

## 🔗 API Endpoints

| Method | Endpoint      | Description          |
| ------ | ------------- | -------------------- |
| GET    | `/todos`      | Get all todos        |
| GET    | `/todos/{id}` | Get todo by ID       |
| POST   | `/todos`      | Create new todo      |
| PUT    | `/todos/{id}` | Update existing todo |
| DELETE | `/todos/{id}` | Delete todo          |

---

## 💡 Future Improvements

* ✅ Add authentication (JWT or OAuth2)
* ✅ Add user accounts
* ✅ Use React/Vue frontend
* ✅ Add due dates and categories for todos

---

## 🧑‍💻 Author

**Mohammed Farves**
🎓 B.E. Computer Science Engineering
💪 Gym-goer | 💻 Developer | 🎥 Tech Creator

📬 Connect with me:

* [YouTube](https://www.youtube.com/@FarvezTech)
* [LinkedIn](https://www.linkedin.com/in/mohammed-f-8a3074244/)
* [GitHub](https://github.com/mohammedfarves)

---

## 🏁 License

This project is open-source and available under the **MIT License**.

````

---

### ✅ To Use It:
1. Create a file named `README.md` in your project root.  
2. Paste the above markdown.  
3. Commit & push to GitHub:
   ```bash
   git add README.md
   git commit -m "Added project documentation"
   git push origin main
````

---

Would you like me to **customize the README with your actual backend and frontend Render URLs** (so it looks clickable and live)?
