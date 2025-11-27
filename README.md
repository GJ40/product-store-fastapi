# 🚀 Product Store

**Product Store** is a fullstack CRUD web application where users can manage products, switch between UI themes, and interact with a clean, modern interface.  
It uses **FastAPI + SQLModel** on the backend and **React + Zustand** on the frontend, with **PostgreSQL** as the database.

---

## 📚 Table of Contents

- [✨ Features](#-features)
- [⚙️ Installation](#️-installation)
- [▶️ Usage](#️-usage)
- [🧰 Technologies Used](#-technologies-used)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Features

- 🔄 Full **CRUD operations** on products
- 🎨 **Theme switching** for customizable UI
- ⚡ Fast, modern stack using **FastAPI**, **React**, and **PostgreSQL**
- 📦 Docker support for easy setup
- 🎯 Organized code using **SQLModel**, **Zustand**, and **Vite**

---

## ⚙️ Installation

You can run the app using **Docker** or by running **frontend & backend separately**.

---

### 🐳 Option 1: Run with Docker (Recommended)

1. **Build containers**

   ```bash
   docker compose build

   ```

2. Start the containers:

   ```shell
   docker compose up --build
   ```

### 🧩 Option 2: Running Services Individually

#### Backend

1. Navigate to the backend directory:

   ```shell
   cd backend
   ```

2. Create a virtual environment:

   ```shell
   python -m venv venv
   ```

3. Activate the virtual environment:

   - On Windows:

     ```shell
     .venv\Scripts\Activate.ps1
     ```

   - On Unix/Linux:

     ```shell
     source venv/bin/activate
     ```

4. Install the requirements:

   ```shell
   pip install -r requirements.txt
   ```

5. Run the app:

   ```shell
   python app/main.py
   ```

#### Frontend

1. Navigate to the frontend directory:

   ```shell
   cd frontend
   ```

2. Install the dependencies:

   ```shell
   npm install
   ```

3. Start the development server:

   ```shell
   npm run dev
   ```

## ▶️ Usage

Once the application is running, you can access it at `http://localhost:5000` for the backend and `http://localhost:5173` for the frontend.

## 🧰 Technologies Used

- Backend
  FastAPI
  SQLModel
  Pydantic
  Uvicorn
  AsyncPG

- Frontend
  React
  Vite
  Zustand
  Tailwind CSS
  DaisyUI

- Database
  PostgreSQL

## 🤝 Contributing

Contributions are welcome! Please follow the guidelines in [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

This project is licensed under the [MIT License](LICENSE).
