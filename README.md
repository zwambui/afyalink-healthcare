# AfyaLink – Healthcare Management Demo

AfyaLink is a small healthcare workflow application built with **FastAPI** and **PostgreSQL**. It demonstrates patient registration, appointment scheduling and appointment status updates.

> **Demo safety:** Use fictional data only. This is an interview/learning project, not a production clinical system. It does not implement authentication, authorization, audit logging, encryption at rest or healthcare regulatory compliance.

## Features
- Register and list patients.
- Schedule appointments for registered patients.
- View appointments and update status (Scheduled, Completed, Cancelled).
- Health endpoint at `/health` and interactive API docs at `/docs`.

## Technology
Python 3.11+, FastAPI, Uvicorn, PostgreSQL, SQLAlchemy 2.x, Jinja2, HTML and CSS.

## Relational schema
**patients**: `id` (primary key), `full_name`, `date_of_birth`, `phone`, `created_at`.

**appointments**: `id` (primary key), `patient_id` (foreign key to `patients.id`), `appointment_date`, `reason`, `status`, `clinical_note`.

Relationship: one patient can have many appointments. The foreign key ensures each appointment belongs to an existing patient.

## Run locally

### 1. Create a PostgreSQL user and database
Run in PostgreSQL as an administrator:

```sql
CREATE USER afyalink_user WITH PASSWORD 'change_me';
CREATE DATABASE afyalink OWNER afyalink_user;
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux/Git Bash:
```bash
source .venv/bin/activate
```

### 3. Install dependencies and configure the database

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and update `DATABASE_URL` if needed:

```env
DATABASE_URL=postgresql+psycopg://afyalink_user:change_me@localhost:5432/afyalink
```

Do not commit `.env` or real credentials.

### 4. Start the app

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000` for the app, `/docs` for API documentation, and `/health` for the health check.

Tables are created automatically for this small demo. A production system should use Alembic migrations, authentication, authorization, audit trails, secrets management, backups and appropriate privacy/security controls.

## Git history

```bash
git log --oneline
```

## Push to GitHub
Create an empty GitHub repository named `afyalink-healthcare` (do not initialize it with a README), then run:

```bash
git remote add origin https://github.com/YOUR-USERNAME/afyalink-healthcare.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. The push must be authenticated through your GitHub account.
