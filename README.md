# Cyber Security Base - Project 1
**University of Helsinki / MOOC.fi Course**

This project demonstrates five common web security vulnerabilities (OWASP Top 10) within a Django web application. It includes the vulnerable code, the fixes, and proof-of-concept screenshots.

## Project Structure
* **`flaws/views.py`**: Contains the logic for the 5 flaws. Each view has a "Vulnerable" section (active) and a "Fix" section (commented out).
* **`templates/`**: HTML files for each vulnerability.
* **`screenshots/`**: "Before" and "After" images proving the flaws and their fixes.

## The 5 Vulnerabilities
1.  **SQL Injection (SQLi)** - `/sql/`
2.  **Cross-Site Scripting (Reflected XSS)** - `/xss/`
3.  **Broken Access Control (IDOR)** - `/idor/1/`
4.  **Cross-Site Request Forgery (CSRF)** - `/csrf/`
5.  **Security Misconfiguration (Sensitive Data Exposure)** - `/logging/`

---

## Installation & Usage

### 1. Prerequisites
* Python 3.x installed.
* `pip` installed.

### 2. Setup
Clone the repository and install Django:
```bash
git clone [https://github.com/YOUR_USERNAME/cyber-security-project-1.git](https://github.com/YOUR_USERNAME/cyber-security-project-1.git)
cd cyber-security-project-1
pip install django

3. Database Initialization
Run the migrations to create the SQLite database:

Bash

python manage.py migrate
4. Create an Admin User
To test the IDOR and SQL Injection flaws properly, you need at least one user in the database.

Bash

python manage.py createsuperuser
Username: admin

Password: (1234)

(Optional: Log in to http://127.0.0.1:8000/admin/ to create extra users like "alice" or "zara" for better testing.)

5. Run the Server
Bash

python manage.py runserver
Access the application at: https://www.google.com/search?q=http://127.0.0.1:8000/