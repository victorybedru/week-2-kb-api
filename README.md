# Knowledge Base API

## Project Overview

The Knowledge Base API is a Django-based backend application developed as part of the Akiba Technologies Backend Development Bootcamp.

The project manages support documentation through a structured database. It allows documents to be organized into categories, assigned tags, linked to authors, and marked as published or unpublished.

The project focuses on Django models, database relationships, migrations, Django Admin, database seeding, ORM queries, and query optimization.

## Technologies Used

- Python
- Django
- PostgreSQL
- Django ORM
- Git and GitHub

## Project Features

- **Document Management:** Store and manage support documents.
- **Categories:** Organize documents into categories.
- **Tags:** Assign multiple tags to documents.
- **Author Relationships:** Associate documents with user accounts.
- **Publishing Status:** Distinguish published and unpublished documents.
- **Django Admin:** Manage categories, tags, and documents through the admin interface.
- **Database Seeding:** Populate the database with sample data using a custom management command.
- **ORM Practice:** Perform filtering, searching, aggregation, annotation, and database updates.
- **Query Optimization:** Reduce unnecessary database queries using `select_related()` and `prefetch_related()`.

## Database Models

The project contains three main models:

| Model | Description |
|---|---|
| Category | Stores document categories. |
| Tag | Stores reusable document tags. |
| Document | Stores document information and relationships. |

### Relationships

- A document belongs to one author.
- A document can belong to one category.
- A document can have multiple tags.
- A category can contain multiple documents.
- A tag can be associated with multiple documents.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/victorybedru/week-2-kb-api.git
cd week-2-kb-api
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Configure the database connection and Django settings using the variables expected by `config/settings.py`.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=knowledge_base_week2
DB_USER=postgres
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Do not commit your `.env` file or expose database passwords and secret keys.

### 5. Create the PostgreSQL Database

Create a PostgreSQL database named:

```text
knowledge_base_week2
```

Make sure the database credentials match your `.env` configuration.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### 8. Seed the Database

Run the custom management command:

```bash
python manage.py seed_data
```

This populates the database with sample categories, tags, authors, and documents.

### 9. Start the Development Server

```bash
python manage.py runserver
```

Open the Django Admin interface:

```text
http://127.0.0.1:8000/admin/
```

Log in using the superuser credentials.

## ORM Practice

ORM exercises are implemented in:

```text
documents/orm_practice.py
```

The exercises demonstrate:

- Retrieving all documents.
- Filtering published and unpublished documents.
- Searching documents.
- Ordering and limiting query results.
- Filtering using related models.
- Counting and aggregating records.
- Using `Q` objects for complex queries.
- Using `F` expressions for database updates.
- Using `annotate()` to calculate document counts.

To execute the practice file:

```bash
python manage.py shell
```

Then, inside the Django shell:

```python
exec(open("documents/orm_practice.py").read())
```

**Note:** The ORM practice file includes an update that increments the views of all documents. Running it again will increment those values again.

## Query Optimization

Query optimization is implemented in:

```text
documents/query_optimization.py
```

The implementation compares an unoptimized query with an optimized query.

The unoptimized version retrieves related author, category, and tag information separately for each document.

The optimized version uses:

- `select_related()` for foreign-key relationships.
- `prefetch_related()` for many-to-many relationships.

### Query Count Comparison

| Implementation | Number of Queries |
|---|---:|
| Unoptimized | 301 |
| Optimized | 2 |

The optimized implementation reduced the number of database queries by approximately **99.34%**.

## Project Structure

```text
week-2-kb-api/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── documents/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   ├── migrations/
│   ├── models.py
│   ├── admin.py
│   ├── orm_practice.py
│   └── query_optimization.py
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Query Optimization Report and Screenshots

The query optimization comparison and explanation are documented separately in:

```text
QUERY_OPTIMIZATION_REPORT.md
```

Debug Toolbar screenshots are stored in the project's `screenshots/` directory.

## Author

Developed as part of the Akiba Technologies Backend Development Bootcamp.