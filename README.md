# Simple Rate Limiter with Django & DRF

This repository contains code examples covering **RateLimiter**.  

## Installation Prerequisites

### 1. Install Python  
Install python-3.7.2 or above and python-pip.  
Reference: [Python Installation Guide](https://docs.python-guide.org/starting/installation/)  

### 2. Install PostgreSQL  
Install PostgreSQL (recommended version 13+).  
Reference: [PostgreSQL Installation Guide](https://www.postgresql.org/download/)  

### 3. Install Postman  
Download and install Postman for API testing.  
Reference: [Postman Download](https://www.postman.com/downloads/)

### 4. Install Memurai (Windows) or Redis (MacOS/Ubuntu)
Download and install Memurai/Redis for chaching and rate limiting.  
Reference: [Memurai Download](https://www.memurai.com/get-memurai)

### 5. Download CSV Files from my Google drive
Download the spreadsheets from drive to have the same column as coded.  
Reference: [Drive link](https://drive.google.com/drive/folders/1OYBYYi6doRWd_jkO-vVwYZpYaeXVpf_Z?usp=sharing)

### 6. Setup Virtual Environment  

#### For macOS/Linux:
```bash
# Install virtual environment
sudo pip install virtualenv

# Make a directory for environments
mkdir envs

# Create virtual environment
virtualenv ./envs/

# Activate virtual environment
source envs/bin/activate
```

#### For Windows (PowerShell):
```bash
# Install virtual environment
pip install virtualenv

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

### 7. Clone Git Repository  
```bash
git clone "https://github.com/abbasabro/Ratelimiter.git"
```

### 8. Install Requirements  
```bash
cd ecomm_dash
pip install -r requirements.txt
```

---

## Project Settings

Open `settings.py` and update the following configurations:

```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        }
    }   
}

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'ratelimiter', # Open pgAdmin and create a database with this name
        'USER' : 'your_username',
        'PASSWORD' : 'your_password',
        'HOST' : 'localhost',
        'PORT' : '5432'
    }
}

INSTALLED_APPS = [
    'ecomm_dash',
    'rest_framework', # Rest Framework Ready to go!
]
```

---

## Run the Server

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Server will start at: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## Test URLs in Postman

### File Upload URL:
## `http://127.0.0.1:8000/api/excel/`
- Open Postman
- Paste this URL
- Select Post Method
- Select body 
- In the key field type file 
- Select file from the dropdown available in the same key field
- Upload one of the file downloaded from the drive 

### Ratelimiter URL:
## `http://127.0.0.1:8000/api/order/`
- Open Postman
- Paste this URL
- Select GET Method
- Send request again and again 5 times to see the affects of rate limiter

---


Now you are good to go 🚀