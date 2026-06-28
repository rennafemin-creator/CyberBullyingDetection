# Cyberbullying Detection

A Django-based web application for detecting and managing cyberbullying complaints and reviews.

## Features

- User authentication and profile management
- Complaint submission and tracking
- Review and rating system
- Admin dashboard for moderation
- Responsive web interface

## Tech Stack

- **Backend:** Django 
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Additional:** Bootstrap, jQuery

## Installation

### Prerequisites
- Python 3.7+
- pip

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rennafemin-creator/CyberBullyingDetection.git
   cd CyberBullyingDetection
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # source venv/bin/activate    # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin account):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Main site: http://localhost:8000/
   - Admin panel: http://localhost:8000/admin/

## Project Structure

```
cyberbullyingdetection/
├── cyberbullyingdetection/     # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── myapp/                       # Main application
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── urls.py                 # URL routing
│   ├── admin.py                # Admin configuration
│   ├── migrations/             # Database migrations
│   ├── static/                 # Static files (CSS, JS, images)
│   └── templates/              # HTML templates
├── templates/                   # Global templates
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
└── db.sqlite3                  # SQLite database (local development)
```

## Usage

### Admin Panel
- Access at `/admin/`
- Log in with your superuser credentials
- Manage users, complaints, and reviews

### User Features
- Register and create an account
- Submit cyberbullying complaints
- Leave reviews and ratings
- Update profile information

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on the GitHub repository.

---

**Author:** rennafemin-creator  
**Repository:** https://github.com/rennafemin-creator/CyberBullyingDetection
