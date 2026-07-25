# 🔐 SecureShield – Authentication Security Simulator

## Overview

SecureShield is an educational Authentication Security Simulator developed as the final project for the Ethical Hacking & Cybersecurity Internship at VaultofCodes.

The application demonstrates how authentication systems respond to password attacks in a safe and controlled environment. It provides an interactive dashboard where users can manually test passwords or run an automated brute-force simulation while viewing attack logs, statistics, and security recommendations.

**Note:** This project is intended solely for educational purposes and does not target or attack any real systems.

## Features

- Secure demo login system
- Manual Password Testing mode
- Automatic Brute Force Simulation
- Authentication Dashboard
- Attack Logs
- Simulation Statistics
- Security Recommendations
- Responsive modern UI
- Protected Routes
- Educational About page

## Technology Stack

### Frontend

- React
- Vite
- Tailwind CSS
- React Router
- Axios
- Framer Motion
- Lucide React

### Backend

- Python
- FastAPI
- Passlib (bcrypt)
- Uvicorn

### Tools

- Git
- GitHub
- VS Code

## Project Structure

```text
SecureShield/
│
├── backend/
│   ├── app/
│   ├── requirements.txt
│   └── main.py
│
├── src/
├── public/
├── package.json
├── tailwind.config.js
└── README.md
```

## Installation

### Clone the repository

```bash
git clone https://github.com/Kavita277/SecureShield.git
cd SecureShield
```

### Frontend

```bash
npm install
npm run dev
```

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

## Demo Credentials

**Username**

```text
admin
```

**Password**

```text
Secure123!
```

## Application Workflow

1. Open the application.
2. Log in using the demo credentials.
3. Access the dashboard.
4. Choose either:
   - Manual Password Testing
   - Automatic Brute Force Simulation
5. View attack logs.
6. Analyze statistics.
7. Review security recommendations.
8. Logout.

## Security Concepts Demonstrated

- Authentication
- Password Verification
- bcrypt Password Hashing
- Brute Force Simulation
- Attack Logging
- Security Recommendations
- Protected Routes

## Future Enhancements

- JWT Authentication
- Multi-user support
- Database integration
- Multi-factor Authentication
- Password Policy Analyzer
- Exportable Reports
- Advanced Attack Visualizations

## Educational Disclaimer

SecureShield has been developed exclusively for educational purposes.

All attack simulations are executed only against the application's built-in demo authentication service.

The application does not interact with or attack any external systems, websites, or third-party services.

## Author

**Kavita Gupta**

B.Tech Cybersecurity Student

Developed as the final project for the Ethical Hacking & Cybersecurity Internship at VaultofCodes.
