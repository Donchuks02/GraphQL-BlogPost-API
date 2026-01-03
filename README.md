# Blog Project (GraphQL API)

This is a Django-based blog application that provides a GraphQL API for creating, reading, updating, and deleting blog posts. It uses Strawberry GraphQL to expose the API endpoints and SQLite for data persistence.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Running the Project](#running-the-project)
- [API Documentation](#api-documentation)
- [Database](#database)
- [Project Layout](#project-layout)
- [Contributing](#contributing)
- [Troubleshooting](#troubleshooting)


## Features

- **Create Blog Posts**: Add new blog posts with title, author, and message content
- **Read Blog Posts**: Retrieve all blog posts or filter by title
- **Retrieve by Limit**: Get a limited number of blog posts
- **Update Blog Posts**: Modify existing blog posts
- **Delete Blog Posts**: Remove blog posts from the database
- **GraphQL API**: Modern API interface with queries and mutations
- **Django Admin Interface**: Built-in admin panel for managing data

## Tech Stack

- **Backend Framework**: Django 6.0
- **API Layer**: Strawberry GraphQL
- **Database**: SQLite3
- **Python Version**: Python 3.x
- **Package Manager**: pip

## Project Structure

```
blogproject/
├── manage.py                    # Django management script
├── db.sqlite3                   # SQLite database
├── README.md                    # This file
├── blogapp/                     # Main Django application
│   ├── __init__.py
│   ├── admin.py                 # Django admin configuration
│   ├── apps.py                  # App configuration
│   ├── models.py                # Database models (BlogPost)
│   ├── schema.py                # GraphQL schema (queries & mutations)
│   ├── types.py                 # GraphQL type definitions
│   ├── urls.py                  # URL routing (blogapp)
│   ├── views.py                 # Django views
│   ├── tests.py                 # Unit tests
│   ├── migrations/              # Database migrations
│   │   ├── __init__.py
│   │   ├── 0001_initial.py      # Initial migration
│   │   └── __pycache__/
│   └── __pycache__/
└── blogproject/                 # Django project configuration
    ├── __init__.py
    ├── asgi.py                  # ASGI configuration
    ├── settings.py              # Django settings
    ├── urls.py                  # Main URL routing
    ├── wsgi.py                  # WSGI configuration
    └── __pycache__/
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone or navigate to the project directory**:
   ```bash
   cd blogproject
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django strawberry-graphql
   ```

   Or if a `requirements.txt` exists:
   ```bash
   pip install -r requirements.txt
   ```


### Environment Variables Setup

1. Create a `.env` file in the project root directory:
   ```bash
   cp .env .env
   ```

2. Edit `.env` and add your settings:
   ```
   SECRET_KEY=your-secret-key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

3. Install python-dotenv:
   ```bash
   pip install python-dotenv
   ```



## Running the Project

### Migrations

First, run database migrations:
```bash
python manage.py migrate
```

### Development Server

Start the development server:
```bash
python manage.py runserver
```

The server will run on `http://localhost:8000/`

### Access the GraphQL API

Once the server is running, navigate to:
```
http://localhost:8000/graphql
```

### Access Django Admin

Navigate to:
```
http://localhost:8000/admin/
```

Create a superuser first:
```bash
python manage.py createsuperuser
```

## API Documentation

### GraphQL Schema

The API is built with Strawberry GraphQL and provides the following operations:

#### Queries (Read Operations)

**Get All Blog Posts**
```graphql
query {
  blogposts {
    id
    title
    author
    message
  }
}
```

**Get Blog Posts by Title**
```graphql
query {
  blogposts(title: "My Post") {
    id
    title
    author
    message
  }
}
```

**Get Limited Blog Posts**
```graphql
query {
  blogpostByLimit(limit: 5) {
    id
    title
    author
    message
  }
}
```

#### Mutations (Create, Update, Delete Operations)

**Create a Blog Post**
```graphql
mutation {
  createBlogpost(
    title: "My First Post"
    author: "John Doe"
    message: "This is my first blog post."
  ) {
    id
    title
    author
    message
  }
}
```

**Update a Blog Post**
```graphql
mutation {
  updateBlogpost(
    id: 1
    title: "Updated Title"
    author: "Jane Doe"
    message: "Updated message content."
  ) {
    id
    title
    author
    message
  }
}
```

**Delete a Blog Post**
```graphql
mutation {
  deletBlogpost(id: 1)
}
```

### Response Format

All API responses follow the standard GraphQL format with `data` and `errors` fields.

Success Response:
```json
{
  "data": {
    "blogposts": [
      {
        "id": 1,
        "title": "Welcome to My Blog",
        "author": "Admin",
        "message": "This is my first blog post."
      }
    ]
  }
}
```

Error Response:
```json
{
  "errors": [
    {
      "message": "BlogPost matching query does not exist."
    }
  ]
}
```

## Database

### Database Model

**BlogPost**
| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key (auto-generated) |
| title | CharField | Blog post title (max 255 characters) |
| author | CharField | Author name (max 255 characters) |
| message | TextField | Blog post content |

### Making Database Changes

If you modify the models:

1. Create migrations:
   ```bash
   python manage.py makemigrations
   ```

2. Apply migrations:
   ```bash
   python manage.py migrate
   ```

## Workflow Example

Here's a typical workflow for using this API:

1. **Create a Blog Post**:
   - Use the `createBlogpost` mutation to add new content
   - Provide title, author, and message

2. **Read Blog Posts**:
   - Use `blogposts` query to retrieve all posts
   - Use `blogpostByLimit` to get a subset

3. **Update a Post**:
   - Use `updateBlogpost` mutation with the post ID
   - Provide updated title, author, and message

4. **Delete a Post**:
   - Use `deletBlogpost` mutation with the post ID

## Troubleshooting

### Port Already in Use
If port 8000 is already in use:
```bash
python manage.py runserver 8001
```

### Database Errors
If you encounter database errors, reset the database:
```bash
# Delete the db.sqlite3 file
rm db.sqlite3
# Run migrations again
python manage.py migrate
```

### Missing Dependencies
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### GraphQL URL Not Found
Verify that the URL pattern in `blogproject/urls.py` includes the GraphQL endpoint at `/graphql`

## Notes

- The project uses SQLite for simplicity
- The GraphQL schema is defined in `blogapp/schema.py`
- Django models are defined in `blogapp/models.py`
- Type definitions for GraphQL are in `blogapp/types.py`



## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Strawberry GraphQL Documentation](https://strawberry.rocks/)
- [GraphQL Basics](https://graphql.org/learn/)
- [Django REST Best Practices](https://www.django-rest-framework.org/)



---

**Last Updated**: January 2, 2026
