# Task 2: Social Media Platform — CodeAlpha Internship

## Tech Stack
- **Backend**: Django 4.2+
- **Database**: MySQL 8
- **Frontend**: Django Templates + Bootstrap 5

## Features
- User registration & login
- Create/delete posts (with images)
- Like posts
- Comment on posts
- Follow/Unfollow users
- Personal profile pages (followers/following count)
- Feed (posts from followed users)
- Explore page (discover users & posts)

## Setup Instructions

### 1. Create MySQL Database
```sql
CREATE DATABASE social_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure Database
Edit `social_project/settings.py` — change `PASSWORD` to your MySQL password.

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

### 7. Access
- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
