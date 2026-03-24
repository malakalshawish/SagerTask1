# Django Weather App Migration Plan

## Overview
Transform your well-architected OOP weather tracker into a full-stack Django web application while maintaining clean code, SOLID principles, and design patterns.

---

## Phase 1: Django Project Setup

### 1.1 Install Django
```bash
cd /Users/malakalshawish/Desktop/Sager/Task1\ -\ Python/WeatherTracker
pip install django
```

### 1.2 Create Django Project Structure
```bash
django-admin startproject weather_project .
python manage.py startapp weather
```

**What This Creates:**
```
WeatherTracker/
├── weather_project/          # Project configuration
│   ├── __init__.py
│   ├── settings.py          # Main settings (database, apps, middleware)
│   ├── urls.py              # Root URL routing
│   ├── wsgi.py              # Web server gateway
│   └── asgi.py              # Async server gateway
├── weather/                  # Your main app
│   ├── __init__.py
│   ├── models.py            # Django models
│   ├── views.py             # HTTP request handlers
│   ├── admin.py             # Admin panel configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Tests
│   └── migrations/          # Database migrations
├── manage.py                # Django CLI tool
└── [Your existing files]
```

### 1.3 Configure settings.py
**Add to INSTALLED_APPS:**
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'weather',  # Your app
]
```

**Configure Database:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'weather.db',
    }
}
```

**Configure Static Files & Templates:**
```python
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'weather/static']

TEMPLATES = [{
    'DIRS': [BASE_DIR / 'weather/templates'],
    # ... rest of config
}]
```

### 1.4 Verify Installation
```bash
python manage.py runserver
# Visit http://localhost:8000 - you should see Django welcome page
```

---

## Phase 2: Convert Models to Django ORM

### 2.1 Transform WeatherRecord Model

**From (SQLAlchemy):**
```python
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class WeatherRecord(Base):
    __tablename__ = 'weather_records'
    id = Column(Integer, primary_key=True, autoincrement=True)
    city = Column(String(100), nullable=False)
    # ... rest
```

**To (Django ORM) in `weather/models.py`:**
```python
from django.db import models

class WeatherRecord(models.Model):
    city = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
    temperature = models.FloatField()
    feels_like = models.FloatField()
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    description = models.CharField(max_length=255)

    class Meta:
        db_table = 'weather_records'
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.city} - {self.temperature}°C at {self.timestamp}"
```

**Key Differences:**
- No `id` field needed (Django creates it automatically)
- Inherit from `models.Model` instead of `Base`
- Use `models.CharField` instead of `Column(String)`
- `__str__` instead of `__repr__` for string representation

### 2.2 Create and Run Migrations
```bash
python manage.py makemigrations weather
python manage.py migrate
```

**What This Does:**
- Django analyzes your models
- Creates migration files (version control for database schema)
- Applies changes to database

---

## Phase 3: Maintain Clean Architecture in Django

### 3.1 Organize Your App Structure

**Create this structure:**
```
weather/
├── models.py                    # Django models
├── views.py                     # Thin HTTP handlers
├── urls.py                      # App URL routing
├── admin.py                     # Admin configuration
├── services/                    # Business logic layer
│   ├── __init__.py
│   └── weather_service.py       # Your existing service (adapted)
├── repositories/                # Data access layer
│   ├── __init__.py
│   └── django_weather_repository.py  # Django ORM adapter
├── interfaces/                  # Abstract base classes
│   ├── __init__.py
│   ├── weather_api_client.py    # Your existing interface
│   └── weather_repository.py    # Your existing interface
├── implementations/             # Concrete implementations
│   ├── __init__.py
│   └── openweather_client.py    # Your existing API client
├── dependencies.py              # Composition root / DI setup
├── templates/                   # HTML templates
│   └── weather/
│       ├── base.html
│       ├── index.html
│       ├── weather_detail.html
│       └── history.html
└── static/                      # CSS, JS, images
    └── weather/
        ├── css/
        │   └── styles.css
        └── js/
            └── app.js
```

### 3.2 Create Django ORM Repository Adapter

**File: `weather/repositories/django_weather_repository.py`**

This implements your `InterfaceWeatherRepository` using Django ORM:

```python
from typing import List
from interfaces.weather_repository import InterfaceWeatherRepository
from weather.models import WeatherRecord

class DjangoWeatherRepository(InterfaceWeatherRepository):
    """Django ORM implementation of weather repository."""

    def save(self, weather_record: WeatherRecord) -> None:
        """Save weather record using Django ORM."""
        weather_record.save()

    def get_all(self) -> List[WeatherRecord]:
        """Retrieve all records."""
        return list(WeatherRecord.objects.all())

    def get_by_city(self, city: str) -> List[WeatherRecord]:
        """Retrieve records for specific city."""
        return list(WeatherRecord.objects.filter(city=city))

    def get_recent(self, limit: int = 10) -> List[WeatherRecord]:
        """Retrieve most recent records."""
        return list(WeatherRecord.objects.order_by('-timestamp')[:limit])
```

**Key Points:**
- Adapter Pattern: Wraps Django ORM behind your interface
- Same interface, different implementation
- Easy to test, easy to swap

### 3.3 Adapt WeatherService

**File: `weather/services/weather_service.py`**

Your existing service needs minimal changes:

```python
from typing import List
from interfaces.weather_api_client import InterfaceWeatherAPIClient
from interfaces.weather_repository import InterfaceWeatherRepository
from weather.models import WeatherRecord  # Import Django model
import utils

class WeatherService:
    """Service layer - business logic remains the same."""

    def __init__(self, api_client: InterfaceWeatherAPIClient,
                 repository: InterfaceWeatherRepository):
        self.api_client = api_client
        self.repository = repository

    def fetch_and_store_weather(self, cities: List[str]) -> None:
        """Fetch and store weather data."""
        for city in cities:
            weather_data = self.api_client.fetch_weather(city)
            if weather_data:
                transformed = utils.transform_weather_data(weather_data)
                # Create Django model instance
                weather_entry = WeatherRecord(**transformed)
                self.repository.save(weather_entry)

    # ... rest of your methods stay the same
```

### 3.4 Set Up Dependency Injection

**File: `weather/dependencies.py`** (Composition Root)

```python
from implementations.openweather_client import OpenWeatherClient
from repositories.django_weather_repository import DjangoWeatherRepository
from services.weather_service import WeatherService
from config import load_config, load_units

_weather_service = None

def get_weather_service() -> WeatherService:
    """Factory function to create/return weather service (singleton)."""
    global _weather_service

    if _weather_service is None:
        # Load configuration
        cfg = load_config()
        units = load_units()

        # Create dependencies
        api_client = OpenWeatherClient(
            api_key=cfg.api_key,
            base_url=cfg.base_url,
            units=units
        )
        repository = DjangoWeatherRepository()

        # Create service
        _weather_service = WeatherService(
            api_client=api_client,
            repository=repository
        )

    return _weather_service
```

**Why This Pattern:**
- Single Responsibility: One place to wire dependencies
- Testability: Easy to swap implementations for testing
- Django-friendly: Simple function, no complex DI framework needed

---

## Phase 4: Create Backend Views (HTTP Layer)

### 4.1 Create URL Routing

**File: `weather_project/urls.py`** (Root URLs)
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('weather.urls')),  # Delegate to app URLs
]
```

**File: `weather/urls.py`** (App URLs)
```python
from django.urls import path
from . import views

app_name = 'weather'

urlpatterns = [
    path('', views.index, name='index'),                          # Home page
    path('weather/<str:city>/', views.weather_detail, name='detail'),  # City detail
    path('history/', views.history, name='history'),               # All records
    path('fetch/', views.fetch_weather, name='fetch'),             # Trigger fetch
]
```

### 4.2 Implement Thin Views

**File: `weather/views.py`**

Views should be thin - they handle HTTP, delegate to service:

```python
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .dependencies import get_weather_service

def index(request):
    """Home page with search form."""
    return render(request, 'weather/index.html')

def weather_detail(request, city):
    """Display weather for specific city."""
    service = get_weather_service()
    records = service.get_weather_by_city(city)

    context = {
        'city': city,
        'records': records,
    }
    return render(request, 'weather/weather_detail.html', context)

def history(request):
    """Display all weather records."""
    service = get_weather_service()
    records = service.get_all_weather_records()

    context = {'records': records}
    return render(request, 'weather/history.html', context)

def fetch_weather(request):
    """Trigger weather fetch for cities."""
    if request.method == 'POST':
        city = request.POST.get('city')
        service = get_weather_service()
        service.fetch_and_store_weather([city])
        return redirect('weather:detail', city=city)

    return redirect('weather:index')
```

**Architecture Notes:**
- Views are thin (5-10 lines each)
- No business logic in views
- Views call service layer
- Service layer does the work
- **SOLID Principle: Single Responsibility**

---

## Phase 5: Build Frontend Templates

### 5.1 Create Base Template

**File: `weather/templates/weather/base.html`**

Base template with common layout (header, footer, navigation):

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Weather Tracker{% endblock %}</title>
    {% load static %}
    <link rel="stylesheet" href="{% static 'weather/css/styles.css' %}">
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <a href="{% url 'weather:index' %}" class="logo">Weather Tracker</a>
            <ul class="nav-links">
                <li><a href="{% url 'weather:index' %}">Home</a></li>
                <li><a href="{% url 'weather:history' %}">History</a></li>
            </ul>
        </div>
    </nav>

    <main class="container">
        {% block content %}
        {% endblock %}
    </main>

    <footer>
        <p>&copy; 2026 Weather Tracker</p>
    </footer>

    {% block scripts %}
    {% endblock %}
</body>
</html>
```

### 5.2 Create Home Page

**File: `weather/templates/weather/index.html`**

```html
{% extends 'weather/base.html' %}

{% block title %}Home - Weather Tracker{% endblock %}

{% block content %}
<div class="hero">
    <h1>Check Weather for Any City</h1>
    <form method="POST" action="{% url 'weather:fetch' %}" class="search-form">
        {% csrf_token %}
        <input type="text" name="city" placeholder="Enter city name..." required>
        <button type="submit">Get Weather</button>
    </form>
</div>

<section class="recent-cities">
    <h2>Quick Access</h2>
    <div class="city-grid">
        <a href="{% url 'weather:detail' city='London' %}" class="city-card">London</a>
        <a href="{% url 'weather:detail' city='Paris' %}" class="city-card">Paris</a>
        <a href="{% url 'weather:detail' city='Tokyo' %}" class="city-card">Tokyo</a>
        <a href="{% url 'weather:detail' city='NewYork' %}" class="city-card">New York</a>
    </div>
</section>
{% endblock %}
```

### 5.3 Create Weather Detail Page

**File: `weather/templates/weather/weather_detail.html`**

```html
{% extends 'weather/base.html' %}

{% block title %}{{ city }} - Weather{% endblock %}

{% block content %}
<div class="weather-detail">
    <h1>Weather in {{ city }}</h1>

    {% if records %}
        {% for record in records %}
        <div class="weather-card">
            <div class="weather-info">
                <h2>{{ record.temperature }}°C</h2>
                <p class="description">{{ record.description }}</p>
            </div>
            <div class="weather-details">
                <div class="detail-item">
                    <span class="label">Feels Like:</span>
                    <span class="value">{{ record.feels_like }}°C</span>
                </div>
                <div class="detail-item">
                    <span class="label">Humidity:</span>
                    <span class="value">{{ record.humidity }}%</span>
                </div>
                <div class="detail-item">
                    <span class="label">Wind Speed:</span>
                    <span class="value">{{ record.wind_speed }} m/s</span>
                </div>
                <div class="detail-item">
                    <span class="label">Recorded:</span>
                    <span class="value">{{ record.timestamp|date:"Y-m-d H:i" }}</span>
                </div>
            </div>
        </div>
        {% endfor %}
    {% else %}
        <p class="no-data">No weather data available for this city.</p>
        <form method="POST" action="{% url 'weather:fetch' %}">
            {% csrf_token %}
            <input type="hidden" name="city" value="{{ city }}">
            <button type="submit">Fetch Weather Data</button>
        </form>
    {% endif %}
</div>
{% endblock %}
```

### 5.4 Create History Page

**File: `weather/templates/weather/history.html`**

```html
{% extends 'weather/base.html' %}

{% block title %}History - Weather Tracker{% endblock %}

{% block content %}
<div class="history">
    <h1>Weather Records History</h1>

    {% if records %}
        <table class="weather-table">
            <thead>
                <tr>
                    <th>City</th>
                    <th>Temperature</th>
                    <th>Description</th>
                    <th>Humidity</th>
                    <th>Wind Speed</th>
                    <th>Timestamp</th>
                </tr>
            </thead>
            <tbody>
                {% for record in records %}
                <tr>
                    <td><a href="{% url 'weather:detail' city=record.city %}">{{ record.city }}</a></td>
                    <td>{{ record.temperature }}°C</td>
                    <td>{{ record.description }}</td>
                    <td>{{ record.humidity }}%</td>
                    <td>{{ record.wind_speed }} m/s</td>
                    <td>{{ record.timestamp|date:"Y-m-d H:i" }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    {% else %}
        <p class="no-data">No weather records found.</p>
    {% endif %}
</div>
{% endblock %}
```

### 5.5 Add CSS Styling

**File: `weather/static/weather/css/styles.css`**

```css
/* Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Navigation */
.navbar {
    background: rgba(255, 255, 255, 0.95);
    padding: 1rem 0;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-size: 1.5rem;
    font-weight: bold;
    color: #667eea;
    text-decoration: none;
}

.nav-links {
    display: flex;
    list-style: none;
    gap: 2rem;
}

.nav-links a {
    color: #333;
    text-decoration: none;
    transition: color 0.3s;
}

.nav-links a:hover {
    color: #667eea;
}

/* Main Content */
main {
    padding: 2rem 0;
}

/* Hero Section */
.hero {
    text-align: center;
    padding: 4rem 0;
    color: white;
}

.hero h1 {
    font-size: 3rem;
    margin-bottom: 2rem;
}

.search-form {
    display: flex;
    justify-content: center;
    gap: 1rem;
    max-width: 600px;
    margin: 0 auto;
}

.search-form input {
    flex: 1;
    padding: 1rem;
    border: none;
    border-radius: 5px;
    font-size: 1rem;
}

.search-form button {
    padding: 1rem 2rem;
    background: #764ba2;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 1rem;
    transition: background 0.3s;
}

.search-form button:hover {
    background: #5a3a7d;
}

/* City Grid */
.recent-cities {
    background: white;
    padding: 2rem;
    border-radius: 10px;
    margin-top: 2rem;
}

.city-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}

.city-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 2rem;
    border-radius: 10px;
    text-align: center;
    text-decoration: none;
    transition: transform 0.3s;
}

.city-card:hover {
    transform: translateY(-5px);
}

/* Weather Cards */
.weather-detail {
    background: white;
    padding: 2rem;
    border-radius: 10px;
}

.weather-card {
    background: #f8f9fa;
    padding: 2rem;
    border-radius: 10px;
    margin-bottom: 1rem;
}

.weather-info h2 {
    font-size: 3rem;
    color: #667eea;
}

.description {
    font-size: 1.5rem;
    text-transform: capitalize;
}

.weather-details {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}

.detail-item {
    display: flex;
    justify-content: space-between;
    padding: 0.5rem;
    background: white;
    border-radius: 5px;
}

.label {
    font-weight: bold;
    color: #666;
}

/* Table */
.history {
    background: white;
    padding: 2rem;
    border-radius: 10px;
}

.weather-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 1rem;
}

.weather-table th,
.weather-table td {
    padding: 1rem;
    text-align: left;
    border-bottom: 1px solid #ddd;
}

.weather-table th {
    background: #667eea;
    color: white;
}

.weather-table tbody tr:hover {
    background: #f8f9fa;
}

/* Footer */
footer {
    text-align: center;
    padding: 2rem;
    color: white;
    margin-top: 2rem;
}

/* Responsive */
@media (max-width: 768px) {
    .hero h1 {
        font-size: 2rem;
    }

    .search-form {
        flex-direction: column;
    }

    .weather-table {
        font-size: 0.9rem;
    }
}
```

---

## Phase 6: Add Django Admin Panel

**File: `weather/admin.py`**

```python
from django.contrib import admin
from .models import WeatherRecord

@admin.register(WeatherRecord)
class WeatherRecordAdmin(admin.ModelAdmin):
    list_display = ['city', 'temperature', 'description', 'timestamp']
    list_filter = ['city', 'timestamp']
    search_fields = ['city', 'description']
    ordering = ['-timestamp']
    readonly_fields = ['timestamp']
```

**Create Admin User:**
```bash
python manage.py createsuperuser
# Follow prompts to create username/password
# Access at http://localhost:8000/admin
```

---

## Phase 7: Testing & Running

### 7.1 Test the Application Flow

```bash
# Run server
python manage.py runserver

# Test URLs:
# http://localhost:8000/              - Home page
# http://localhost:8000/history/      - All records
# http://localhost:8000/admin/        - Admin panel
```

### 7.2 Manual Testing Checklist

- [ ] Home page loads correctly
- [ ] Search form submits and fetches weather
- [ ] Weather detail page displays data
- [ ] History page shows all records
- [ ] Admin panel accessible and functional
- [ ] Navigation links work
- [ ] CSS styling applied correctly
- [ ] Responsive design works on mobile

---

## Phase 8: Optional Enhancements

### 8.1 Add REST API (Django REST Framework)

```bash
pip install djangorestframework
```

**Create API endpoints for:**
- GET `/api/weather/` - List all records
- GET `/api/weather/<city>/` - Get city weather
- POST `/api/weather/fetch/` - Trigger fetch

### 8.2 Add JavaScript for Dynamic Features

- Auto-refresh weather data
- Search suggestions
- Charts for temperature trends
- Real-time updates without page reload

### 8.3 Add User Authentication

- User accounts
- Save favorite cities
- Personal weather dashboards
- Email notifications

---

## Architecture Summary

### Clean Architecture Layers:

```
┌─────────────────────────────────────────┐
│         Presentation Layer              │
│  (Templates, Static Files, Views)       │
│  - Thin views handle HTTP only          │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│         Service Layer                    │
│  (WeatherService - Business Logic)      │
│  - Orchestrates operations               │
│  - No Django dependencies                │
└──────┬────────────────┬─────────────────┘
       │                │
┌──────▼───────┐  ┌────▼─────────────────┐
│ API Client   │  │  Repository          │
│ (External)   │  │  (Django ORM Adapter)│
└──────────────┘  └──────────────────────┘
```

### SOLID Principles Applied:

1. **Single Responsibility:**
   - Views: HTTP handling only
   - Service: Business logic only
   - Repository: Data access only

2. **Open/Closed:**
   - Use interfaces for API clients and repositories
   - Extend via inheritance, not modification

3. **Liskov Substitution:**
   - Any repository implementation is swappable
   - Any API client implementation is swappable

4. **Interface Segregation:**
   - Small, focused interfaces
   - Clients don't depend on unused methods

5. **Dependency Inversion:**
   - Service depends on abstractions (interfaces)
   - Concrete implementations injected via factory

### Design Patterns Used:

- **Repository Pattern**: Data access abstraction
- **Adapter Pattern**: Django ORM adapter
- **Strategy Pattern**: Swappable API clients
- **Dependency Injection**: Via factory function
- **Service Layer**: Business logic isolation
- **Template Method**: Django CBVs (optional)
- **MVC/MTV**: Overall architecture

---

## Next Steps

Choose where to start:

1. **Phase 1**: Set up Django project structure
2. **Phase 2**: Convert models and run migrations
3. **Phase 3**: Adapt your service layer
4. **Phase 4**: Create views and URLs
5. **Phase 5**: Build frontend templates

**Recommendation**: Follow phases sequentially for best results.

When ready to begin, say which phase you'd like to start with!
