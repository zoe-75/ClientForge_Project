# ClientForge Architecture Documentation

> This document explains the architectural decisions behind ClientForge. Rather than only documenting what was built, it explains why each component exists, how different parts interact, and the design principles guiding the project.

---

# Table of Contents

1. Vision
2. Project Goals
3. Architecture Overview
4. Application Structure
5. Authentication Architecture
6. Authorization & Security
7. Database Design
8. Client Management Architecture
9. Request Lifecycle
10. Why Django?
11. Scalability Decisions
12. Future Architecture
13. Lessons Learned

---

# 1. Vision

ClientForge is being developed as a modern Customer Relationship Management (CRM) platform.

The objective is not simply to build another CRUD application but to understand how production software is designed, implemented, secured, and scaled.

Every feature added to ClientForge must satisfy three requirements:

* Solve a real business problem.
* Follow sound software engineering practices.
* Be extensible without requiring major rewrites.

---

# 2. Project Goals

The project has two equally important goals.

## Goal 1 — Build a Production-Ready CRM

The application should eventually support:

* Authentication
* Client Management
* Project Tracking
* Dashboard Analytics
* REST APIs
* React Frontend
* AI Assistance
* Third-Party Authentication
* SaaS Deployment

---

## Goal 2 — Learn Professional Backend Engineering

Every implementation should teach concepts such as:

* Application Architecture
* Authentication
* Authorization
* Database Relationships
* API Design
* Security
* Scalability
* Maintainability

The emphasis is on understanding **why** a solution is chosen, not simply making features work.

---

# 3. High-Level Architecture

ClientForge currently follows a layered architecture.

```text
Browser
    │
    ▼
URL Routing
    │
    ▼
Views
    │
    ▼
Forms
    │
    ▼
Models
    │
    ▼
Database
```

Responsibilities are separated to keep the application maintainable.

* URLs determine where requests go.
* Views coordinate application logic.
* Forms validate user input.
* Models represent business entities.
* The database stores application state.

---

# 4. Application Structure

The project is divided into independent Django applications.

## accounts

Responsible for identity management.

Responsibilities:

* Registration
* Login
* Logout
* User model
* Authentication

The authentication system is intentionally isolated from business logic.

---

## crm

Responsible for the application's core functionality.

Responsibilities:

* Client Management
* Project Management
* Dashboard
* Reports
* Future Analytics

This separation keeps authentication concerns independent from CRM functionality.

---

# 5. Authentication Architecture

## Why a Custom User Model?

Django provides a default user model that authenticates users with usernames.

ClientForge intentionally replaces this with a custom implementation.

Reasons:

* Email is easier for users to remember.
* Email is unique.
* Most modern SaaS applications use email authentication.
* Future Google OAuth integration becomes more straightforward.
* Future API authentication remains consistent.

The custom model was implemented before any migrations were finalized because changing authentication models later is significantly more difficult.

---

## Email as the Primary Identifier

The authentication system uses:

* Email
* Password

instead of:

* Username
* Password

The email field therefore becomes the primary login identifier.

---

## Session-Based Authentication

ClientForge currently uses Django's built-in session authentication.

Authentication flow:

1. User submits credentials.
2. Django validates them.
3. A server-side session is created.
4. The browser stores only the session ID.
5. Every subsequent request identifies the logged-in user using that session.

Advantages:

* Secure by default.
* Well integrated with Django.
* Excellent for server-rendered applications.
* Easy logout support.

JWT authentication is intentionally postponed until the REST API phase because APIs and browser-rendered applications have different authentication requirements.

---

# 6. Authorization & Security

Authentication answers:

> Who are you?

Authorization answers:

> What are you allowed to access?

ClientForge enforces authorization at multiple levels.

---

## Route Protection

Sensitive pages require authentication.

Unauthenticated users are redirected to the login page before any business logic executes.

---

## Object Ownership

Authentication alone is insufficient.

Users should only access records they own.

Example:

```python
Client.objects.filter(user=request.user)
```

This guarantees that users retrieve only their own data.

---

## Detail Views

Objects are retrieved using ownership-aware queries.

Example:

```python
get_object_or_404(
    Client,
    pk=pk,
    user=request.user
)
```

Even if another user's object ID is guessed manually, the request fails because ownership is verified during lookup.

---

# 7. Database Design

The application currently uses three primary entities.

```text
User
 │
 └── Client
       │
       └── Project
```

This hierarchy reflects real business relationships.

A business user owns multiple clients.

Each client may have multiple projects.

---

## Why Project Does Not Store User

Projects belong to clients.

Clients already belong to users.

Adding another user field to Project would duplicate information and increase the possibility of inconsistent data.

Ownership can always be determined through:

Project → Client → User

This keeps the database normalized.

---

# 8. Client Management Architecture

Client CRUD operations follow the standard lifecycle.

Create

* Validate data.
* Associate the authenticated user.
* Save.

Read

* Return only records owned by the current user.

Update

* Load existing record.
* Validate modifications.
* Save.

Delete

* Verify ownership.
* Remove record.

Every operation enforces ownership before modifying data.

---

# 9. Request Lifecycle

Every browser request follows the same sequence.

1. Browser sends HTTP request.
2. Django URL dispatcher selects a view.
3. Authentication determines the current user.
4. View performs authorization checks.
5. ORM retrieves data.
6. Template renders HTML.
7. HTML is returned to the browser.

Understanding this lifecycle is fundamental because every feature eventually follows the same pattern.

---

# 10. Why Django?

Several frameworks could implement ClientForge.

Django was chosen because it provides:

* Mature authentication
* Robust ORM
* Security features
* Excellent admin interface
* Strong ecosystem
* Rapid development

The objective is to understand backend architecture before introducing frontend complexity.

---

# 11. Scalability Decisions

Several decisions were made specifically to reduce future refactoring.

## Separate Applications

Authentication is isolated from CRM functionality.

Future additions become easier without tightly coupling unrelated features.

---

## Custom User Model Early

Changing user models after production deployment is difficult.

Implementing it first avoids expensive future migrations.

---

## User Ownership

Every business object belongs to an authenticated user.

This makes future multi-tenant SaaS deployment much easier.

---

## Incremental Development

Instead of building everything simultaneously, the project grows in layers.

Foundation

↓

Authentication

↓

Business Models

↓

CRUD

↓

Dashboard

↓

REST API

↓

React

↓

AI

Each completed layer becomes the foundation for the next.

---

# 12. Future Architecture

The architecture will evolve as the project grows.

## Backend

* Django REST Framework
* JWT Authentication
* Permissions
* Pagination
* Filtering
* Search

---

## Frontend

* React
* Vite
* API Consumption
* Protected Routes
* State Management

---

## AI

Planned AI capabilities include:

* Client Meeting Summaries
* Requirement Extraction
* Project Recommendations
* Productivity Assistance

The AI layer will consume existing application data rather than replacing existing workflows.

---

# 13. Lessons Learned

Several important software engineering lessons have already emerged during development.

* Authentication should be designed before business features.
* A custom user model is easiest to implement at the beginning of a project.
* Object ownership is just as important as authentication.
* Security should be enforced in database queries, not only in the user interface.
* Clear application boundaries improve maintainability.
* Understanding architecture is more valuable than memorizing syntax.
* Small, tested milestones reduce the risk of large, difficult-to-debug changes.

---

# Current Status

Completed:

* Project Architecture
* Custom Authentication
* Session Authentication
* Authorization
* Client Model
* Project Model
* Client CRUD

Next:

* Dashboard Layer
* Project CRUD
* Search
* Filtering
* Pagination
* Django REST Framework
* React Frontend
* AI Integration

---

This document will evolve alongside the project. Architectural decisions should be updated whenever major design changes are introduced so that the reasoning behind the code remains as valuable as the implementation itself.
