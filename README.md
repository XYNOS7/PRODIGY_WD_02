

# 👨‍💼 Prodigy EMS – Employee Management System (Admin CRUD)

> A full-featured, admin-powered **Employee Management System** built with **Flask**, featuring secure CRUD operations, modern UI/UX with animated transitions, session-based admin access, and a polished dashboard interface. Built as part of the **Prodigy InfoTech Internship Task 2**.

---

## 🚀 Features

* ✅ Admin Login with Session Management
* ✅ Add New Employee (Full Name, Username, Password)
* ✅ Edit Existing User Info
* ✅ Delete Employee Records
* ✅ SQLite Integration for Lightweight Storage
* ✅ Flash Messages for CRUD Feedback (Success/Error)
* ✅ Fully Responsive & Modern Admin Dashboard
* ✅ Animated Transitions + Notification Popup
* ✅ Google Material Icons for Clean & Professional UI

---

## 🖥️ Screenshots

| Admin Login                                             | Admin Dashboard                                                 | 
| ------------------------------------------------------- | --------------------------------------------------------------- | 
| ![Login](https://i.postimg.cc/BbPk7J9P/Screenshot-2025-08-06-235402.png) | ![Dashboard](https://i.postimg.cc/zB2YPdy6/Screenshot-2025-08-06-235327.png) | 

---

## ⚙️ Tech Stack

* **Backend**: Python + Flask
* **Database**: SQLite3
* **Frontend**: HTML5, CSS3, JavaScript
* **UI Libraries**: Google Fonts, Material Icons
* **UX Effects**: Animated Flash Alerts, Slide-in Effects, Glassmorphism (Optional)

---

## 📁 Project Structure

<pre>
employee-management-system/
│
├── templates/
│   ├── admin_dashboard.html
│   ├── admin_login.html
│   ├── admin_edit_user.html
│   ├── admin_add_user.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│
├── users.db
├── app.py
├── requirements.txt
└── README.md
</pre>

---

## ✅ Prerequisites

* Python 3.8+
* `pip` installed
* SQLite3 (comes with Python)

---

## 🔧 Setup Instructions

```bash
# Clone the repository
git clone https://github.com/yourusername/prodigy-ems.git
cd prodigy-ems

# (Optional) Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate     # On Windows
# source venv/bin/activate  # On Mac/Linux

# Install required packages
pip install -r requirements.txt

# Run the Flask app
python app.py
```

---

## 🌐 Access the App

* User Access: `http://127.0.0.1:5000/`
* Admin Login: `http://127.0.0.1:5000/admin-login`
* Admin Dashboard: `http://127.0.0.1:5000/admin-dashboard`

---

## 🛠️ Admin Utilities

* `@admin_required` decorator protects dashboard routes.
* Flash messages for real-time user feedback.
* Clean UI with edit & delete buttons styled with iconography.
* All forms are validated, and errors are handled gracefully.

---

## 📌 Notes

* Ensure `users.db` is writable and in the root directory.
* For deployment, use a proper WSGI server (e.g., Gunicorn).
* Replace `app.secret_key` with an environment-secured key.
* Store sensitive credentials outside source files in production.

---

## 🧠 Credits

* Internship Project @ **Prodigy InfoTech**
* UI Design Inspired by Modern Admin Dashboards
* Flash Message UX powered by native Flask flashing + custom animation

---

## 📄 License

Licensed under the [MIT License](LICENSE).

---

## ⭐️ Show Some Love

If you found this project helpful:

* ⭐ Star it on GitHub
* 🧑‍💻 Fork it and extend the features
* 🔁 Share it with your fellow developers

---

## ✅ Next Steps You Can Take

* Add pagination for user list
* Add search & filtering in the dashboard
* Add role-based access (Admin/User)
* Deploy to Render/Heroku with production configurations

