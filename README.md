Alemeno Backend Internship - Submission (Minimal Working Backend)

Contents:
- Django project with DRF (credit_system, core app)
- APIs:
  POST /api/register/  -> register customer
  POST /api/check-eligibility/ -> check loan eligibility
- Management command to load Excel data: python manage.py load_data --sync
- Docker-compose to run locally (web, db, redis, worker)
- data/ contains the provided Excel files (customer_data.xlsx, loan_data.xlsx)

How to run locally (without docker):
1. python -m venv venv
2. source venv/bin/activate
3. pip install -r requirements.txt
4. Create a local Postgres and configure .env or set DATABASE_ env vars
5. python manage.py migrate
6. Place the excel files inside ./data/ (they are included)
7. python manage.py load_data --sync
8. python manage.py runserver

How to run with docker-compose:
1. docker-compose up --build
2. (The web service runs migrations on start)

Demo Video Prompt (for screen recording / voiceover)
---------------------------------------------------
Record a 3-4 minute demo showing:
1. Project root and brief mention of tech stack (Django, DRF, Postgres, Celery)
2. Start server (or mention docker-compose up)
3. Show how to run data ingestion: python manage.py load_data --sync
4. Use curl or Postman to POST /api/register/ with sample JSON and show response
5. Use curl/Postman to POST /api/check-eligibility/ and show approval + monthly_installment calculation
6. Show a sample loan record in Django admin or via GET endpoint (optional)
Voiceover script (copy-paste ready):
"Hello, I'm <Name>. This is a 4-minute demo of the Alemeno Credit Approval System — a Django REST backend that ingests provided Excel datasets, exposes a register API and an eligibility-check API, and demonstrates automatic EMI calculation and simple credit scoring. I'll run the data loader, register a new customer, and check eligibility for a loan to show the expected behavior..."

Solution Document Prompt (for writing a 1-2 page working solution doc)
-----------------------------------------------------------------------
Write a concise 1-2 page solution document including:
- Problem statement & objectives
- Tech stack and architecture diagram (brief)
- Data ingestion approach (background task via Celery + pandas)
- API details (endpoints, sample request/responses)
- Business logic for credit score and approval rules
- How to run the app (docker-compose / local steps)
- Known limitations & future improvements

Included Demo & Solution prompts are ready to paste into your recording tool description or into ChatGPT to generate scripts/docs.
