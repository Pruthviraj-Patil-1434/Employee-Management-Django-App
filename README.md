# Employee Management System – Django

## 📌 Description

The Employee Management System is a web-based CRUD application developed using the Django framework.  
It allows users to add, view, update, and delete employee records efficiently. The application uses SQLite as the database and HTML with Django templates for the frontend.

This project was developed to gain hands-on experience in backend development using Django, including working with models, views, URLs, templates, and Django ORM.

---

## 🚀 Features

- Add employee details  
- View all employees  
- Update employee information  
- Delete employee records   
- SQLite database integration  
---

## 🛠️ Technologies Used

- Python  
- Django  
- SQLite  
- HTML (Django Templates)  

---

## 📂 Project Structure
```
employee_management_Django_App/
├── myapp/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── emp/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── templates/
│   └── emp/
│       ├── home.html
│       ├── add_emp.html
│       ├── update.html
│       └── navbar.html
│
├── db.sqlite3
├── manage.py
└── README.md
```


---

## 📸 Screenshots

> Add screenshots of your application UI below.  
> Create a folder named `screenshots/` in the project root and place your images there.

### Employee List Page
![Employee List](screenshots/home.png)

### Add Employee Page
![Add Employee](screenshots/addemp.png)

### Update Employee Page
![Update Employee](screenshots/update.png)

---

## ⚠️ Important Note

🚨 **Application Entry Point**

The application starts at: http://127.0.0.1:8000/emp/home
- Make sure the Django development server is running before accessing the URL.

---

🧠 Learning Outcomes

- Django project and app structure
- Django ORM for database operations
- CRUD functionality implementation
- Template rendering using Django
- SQLite database usage

