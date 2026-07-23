# 🚁 DroneRoute Aerial Delivery Cloud

A Cloud-Based Drone Fleet & Delivery Management Platform deployed on AWS.

---

## 📌 Overview

DroneRoute Aerial Delivery Cloud is a cloud-hosted web application that simulates the management of drone-based deliveries. The platform allows administrators to manage drones, deliveries, monitor fleet status, and maintain delivery records through a centralized dashboard.

The application is deployed on Amazon Web Services (AWS) using an EC2 Ubuntu instance with Flask, Gunicorn, Nginx, and MySQL. It demonstrates cloud deployment, web hosting, database integration, monitoring, and basic DevOps practices.

---

## ✨ Features

- Secure Login System
- Dashboard with delivery statistics
- Drone Management
  - Add drones
  - Update drone information
  - Delete drones
  - View drone status
- Delivery Management
  - Create deliveries
  - Track delivery status
  - Update deliveries
- MySQL Database Integration
- AWS EC2 Cloud Deployment
- Nginx Reverse Proxy
- Gunicorn Application Server
- Health Monitoring Script
- Automated MySQL Backup Script

---

## 🏗️ System Architecture

```
                User
                  │
                  ▼
             Web Browser
                  │
                  ▼
             Nginx Server
                  │
                  ▼
          Gunicorn WSGI Server
                  │
                  ▼
             Flask Application
                  │
                  ▼
            MySQL Database
```

Hosted on:

- AWS EC2 (Ubuntu)
- AWS VPC
- Public Subnet
- Security Group

---

## 🛠️ Technology Stack

| Component | Technology |
|------------|------------|
| Backend | Python Flask |
| Database | MySQL |
| Web Server | Nginx |
| WSGI Server | Gunicorn |
| Cloud Platform | Amazon AWS EC2 |
| Operating System | Ubuntu Server |
| Scripting | Bash |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```
DroneRoute/
│
├── app.py
├── requirements.txt
├── drones.db / MySQL Database
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── drones.html
│   └── deliveries.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── scripts/
│   ├── health_monitor.sh
│   └── mysql_backup.sh
│
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/drone-route.git

cd drone-route
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🗄 Database Setup

Create the MySQL database.

```sql
CREATE DATABASE droneroute;
```

Update the database configuration inside the Flask application with your credentials.

---

## ▶️ Run the Application

```bash
python app.py
```

The application will be available at

```
http://127.0.0.1:5000
```

---

## ☁ AWS Deployment

Deploy the application using:

- Ubuntu EC2 Instance
- Flask
- Gunicorn
- Nginx
- MySQL
- AWS Security Groups
- AWS VPC

Deployment Flow:

```
GitHub
   │
   ▼
AWS EC2
   │
   ▼
Gunicorn
   │
   ▼
Nginx
   │
   ▼
Public IP / Domain
```

---

## 📊 Database Tables

### Drones

| Field | Description |
|-------|-------------|
| Drone ID | Unique identifier |
| Name | Drone name |
| Status | Available / Busy |
| Battery | Battery percentage |

### Deliveries

| Field | Description |
|-------|-------------|
| Delivery ID | Unique identifier |
| Customer Name | Customer details |
| Destination | Delivery location |
| Drone Assigned | Drone handling delivery |
| Status | Pending / In Transit / Delivered |

---

## 📈 Monitoring

The project includes shell scripts for:

- Application health monitoring
- Automatic MySQL backups

These scripts help maintain uptime and ensure database recovery.

---

## 🎯 Learning Outcomes

This project demonstrates:

- Cloud Computing
- AWS EC2 Deployment
- Linux Server Administration
- Flask Web Development
- MySQL Database Integration
- Reverse Proxy Configuration
- Gunicorn Deployment
- Basic DevOps Practices
- Monitoring & Backup Automation

---

## 🔮 Future Enhancements

- Live GPS Tracking
- Interactive Maps Integration
- Drone Battery Analytics
- Route Optimization
- REST API
- Role-Based Authentication
- Email Notifications
- Docker Containerization
- CI/CD Pipeline
- AWS RDS Integration
- CloudWatch Monitoring

---

## 👨‍💻 Author

**Viketh Hegde**

**DroneRoute Aerial Delivery Cloud**

B.Tech Computer Science Engineering

---

## 📄 License

This project is developed for educational and academic purposes.
