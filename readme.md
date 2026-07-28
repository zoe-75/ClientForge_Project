# ClientForge CRM

> A modern Customer Relationship Management (CRM) platform built with Django, designed to help businesses manage clients, projects, and workflows while serving as a production-grade learning project for full-stack development.

---

# Project Overview

ClientForge is more than just a CRUD application. It is being developed as a scalable CRM platform while simultaneously serving as a structured journey into professional backend engineering.

The project is intentionally built in phases, with every architectural decision documented and understood before moving forward.

The long-term vision is to evolve ClientForge from a traditional Django application into a modern SaaS platform with:

* Secure Authentication
* Client Management
* Project Management
* REST API
* React Frontend
* AI-powered productivity features
* Third-party Authentication (Google OAuth and others)
* Deployment to production

---

# Current Development Stage

**Phase 1 – Foundation** ✅

The project currently includes:

* Project Architecture
* Custom Authentication System
* Session-based Authentication
* User Authorization
* Client Data Model
* Project Data Model
* Full Client CRUD Operations
* User Data Isolation

---

# Technology Stack

## Backend

* Python 3
* Django
* SQLite (Development)

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* Django Templates

## Authentication

* Django Authentication System
* Custom User Model
* Email-based Login
* Session Authentication

---

# Project Structure

```text
ClientForge/
│
├── accounts/
│   ├── Custom User Model
│   ├── Authentication
│   ├── Forms
│   ├── Views
│   └── URLs
│
├── crm/
│   ├── Client Model
│   ├── Project Model
│   ├── CRUD Operations
│   ├── Forms
│   ├── Views
│   └── URLs
│
├── templates/
│
├── static/
│
├── config/
│
└── manage.py
```

---

# Features Implemented

## 1. Custom Authentication System

Instead of Django's default username authentication, ClientForge uses a custom authentication system based on email addresses.

Features include:

* Custom User model
* Email as unique identifier
* Username removed
* Custom User Manager
* Django Admin integration
* Email + Password login

This architecture makes future integrations such as Google OAuth significantly easier.

---

## 2. Session-Based Authentication

Authentication currently uses Django's built-in session framework.

Implemented features:

* User Registration
* Login
* Logout
* Session Persistence
* Protected Routes

After successful login, Django creates a server-side session while the browser stores only a session ID inside a secure cookie.

Every request automatically identifies the logged-in user through:

```python
request.user
```

---

## 3. Route Protection

Sensitive pages are protected using Django's authentication decorators.

Protected views require users to authenticate before accessing CRM functionality.

Configuration includes:

* LOGIN_URL
* LOGIN_REDIRECT_URL
* LOGOUT_REDIRECT_URL

---

## 4. CRM Data Architecture

The database follows a hierarchical ownership model.

```
User
│
└── Client
      │
      └── Project
```

This design ensures every piece of business data belongs to a specific authenticated user.

---

# Client Model

Each Client contains:

* Name
* Email
* Phone
* Company
* Notes
* Created Date

Every client belongs to exactly one user.

---

# Project Model

Each Project contains:

* Name
* Description
* Status
* Deadline
* Created Date

Each project belongs to a client.

---

# Security Model

One of the primary design goals of ClientForge is data isolation.

Every authenticated user can only access their own records.

Example:

```python
Client.objects.filter(user=request.user)
```

This ensures that:

* User A cannot access User B's clients.
* User B cannot modify User A's projects.

Object ownership is enforced throughout the application.

---

# Client CRUD

ClientForge currently supports full CRUD functionality.

Implemented operations include:

### Create

Create a new client linked to the authenticated user.

### Read

Display only clients owned by the logged-in user.

### Detail View

View detailed information about a specific client.

### Update

Modify existing client information.

### Delete

Remove client records securely.

---

# Design Principles

This project is intentionally being built with software engineering best practices in mind.

Current principles include:

* Separation of concerns
* Modular application structure
* Authentication before business logic
* User-owned data
* Scalable architecture
* Clean code organization
* Incremental development

---

# Development Roadmap

## ✅ Completed

* Django Project Setup
* Application Architecture
* Bootstrap Integration
* Custom User Model
* Email Authentication
* Registration
* Login
* Logout
* Session Authentication
* User Authorization
* Client Model
* Project Model
* Client CRUD

---

## 🚧 Next

* Dashboard Statistics
* Project CRUD
* Search
* Filtering
* Pagination
* User Profile
* Password Reset
* Email Verification

---

## Future

* Django REST Framework
* JWT Authentication
* React Frontend
* API Consumption
* AI Client Notes Summarizer
* Google OAuth
* File Uploads
* Notifications
* Activity Logs
* Production Deployment

---

# Local Installation

Clone the repository:

```bash
git clone <https://github.com/zoe-75/ClientForge_Project.git>
```

Navigate into the project:

```bash
cd ClientForge
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

---

# Learning Goals

ClientForge is intentionally designed to provide hands-on experience with:

* Django
* Database Design
* Authentication Systems
* Authorization
* CRUD Architecture
* Object Relationships
* Session Management
* REST APIs
* React Integration
* AI Integration
* SaaS Architecture

---

# License

This project is currently being developed for educational purposes, portfolio development, and future commercial expansion.

---

## Author

**Zoe Elijah**

Software Developer

Building scalable business software with Django, React, and AI-powered solutions.
