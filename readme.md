# Finance Dashboard Backend

## Overview

This project is a backend system for managing financial records and providing dashboard analytics.
It supports role-based access control and allows different users to interact with financial data based on their permissions.

The system exposes REST APIs to manage financial entries and generate dashboard summaries such as total income, total expenses, and net balance.



## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite



## Features

### User Management

Users have roles that define their access level in the system.

Supported roles:

* Viewer – Can view dashboard data
* Analyst – Can view financial records and dashboard data
* Admin – Can create, update, and delete financial records and manage users



### Financial Records

The backend allows managing financial entries with the following fields:

* Amount
* Type (Income / Expense)
* Category
* Date
* Notes

Supported operations:

* Create records
* View records
* Update records
* Delete records



### Dashboard Summary

The dashboard API provides aggregated financial data including:

* Total Income
* Total Expenses
* Net Balance

Endpoint:


GET /dashboard/summary/


### Filtering Support

Records can be filtered using query parameters.

Examples:


GET /records/?type=income
GET /records/?category=food
GET /records/?date=2026-04-06


## API Endpoints

### Users

GET  /users/
POST /users/


### Financial Records


GET    /records/
POST   /records/
PUT    /records/{id}/
DELETE /records/{id}/


### Dashboard


GET /dashboard/summary/


## Access Control

The system uses role-based permissions.

| Role    | Permissions                                       |
| ------- | ------------------------------------------------- |
| Viewer  | View dashboard data                               |
| Analyst | View financial records and dashboard              |
| Admin   | Full access to create, update, and delete records |

Roles are passed through request headers during API calls.

Example header:

role: admin

## Running the Project

Install dependencies:


pip install django
pip install djangorestframework
pip install django-filter


Run migrations:

python manage.py migrate

Start the development server:
python manage.py runserver

The server will run at:


http://127.0.0.1:8000/

## Database

SQLite is used as the default database for simplicity.



## Assumptions

Authentication is simplified by passing the user role in the request header.
This was done to focus on backend logic and role-based access control rather than full authentication implementation.
