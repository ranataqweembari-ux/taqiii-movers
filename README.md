
# 🚌 TAQIII MOVERS
### Enterprise Bus Company Management System

<p align="center">

**A Modern, Django-Powered Platform for Bus Fleet, Route, Driver, Terminal and Trip Management**

</p>

---

## 📌 Project Overview

**TAQIII MOVERS** is a web-based Bus Company Management System developed using **Python and Django**. The purpose of this project is to provide a centralized platform for managing the major operational activities of a bus transportation company.

Managing a transportation business involves several interconnected operations, including bus fleet management, company records, driver information, terminal management, route planning, trip scheduling, passenger seat arrangements, maintenance records and operational reporting.

When these activities are handled manually or through separate systems, organizations may experience difficulties maintaining accurate records, monitoring fleet availability, coordinating schedules and accessing important operational information.

TAQIII MOVERS aims to organize these operations through a centralized management platform with a structured database, role-based access control and a professional administrative interface.

The system is designed to make transportation management more organized, accessible and efficient by bringing essential operational information together in one place.

---

## 🎯 Project Objectives

The primary objectives of TAQIII MOVERS are:

- Develop a centralized platform for bus company operations.
- Maintain organized records of bus companies and their vehicles.
- Manage bus registration numbers, fleet numbers, models and seating capacities.
- Maintain driver profiles and driving license information.
- Manage terminals and transportation routes.
- Organize route stops and their sequence.
- Schedule trips by assigning buses, drivers and routes.
- Reduce scheduling conflicts through application-level validation.
- Maintain bus seat information and seating layouts.
- Monitor vehicle maintenance records.
- Provide role-based access to authorized staff.
- Display important operational information through a dashboard.
- Support better operational monitoring through reports and activity records.

---

## ✨ Key Features

### 1. Dashboard and Overview

The dashboard provides a centralized overview of important transportation operations.

It is intended to help authorized users understand the current operational state of the system without navigating through every individual module.

Key information includes:

- Bus and fleet statistics.
- Registered bus companies.
- Driver information.
- Route and terminal records.
- Scheduled trip information.
- Operational status indicators.
- Important system activity.

Dashboard information is connected to the application's database.

### 2. Bus Company Management

The Companies module manages information about transportation companies registered in the system.

Company records include:

- Company name.
- Registration number.
- Contact number.
- Email address.
- Business address.
- Company status.

This module provides a structured way to maintain information about the main transportation organization and its partner companies.

### 3. Bus Fleet Management

The Fleet module is responsible for managing bus records and vehicle information.

Each bus can contain information such as:

- Registration number.
- Fleet number.
- Associated bus company.
- Manufacturer.
- Bus model.
- Bus type.
- Seating capacity.
- Seat layout configuration.
- Manufacturing year.
- Operational status.
- Additional facilities.

The system also includes bus seat records and maintenance-related information.

### 4. Driver Management

The Drivers module maintains information about drivers associated with transportation operations.

Driver records include:

- Full name.
- CNIC number.
- Driving license number.
- License expiry date.
- Contact number.
- Emergency contact.
- Residential address.
- Driving experience.
- Employment status.

This information helps administrators maintain driver records and assign drivers to scheduled trips.

### 5. Terminal Management

The Terminals module manages transportation terminals and operational stops.

Terminal information includes:

- Terminal name.
- City.
- Complete address.
- Contact number.
- Manager name.

Terminals are connected with route planning and trip operations.

### 6. Route Management

The Routes module manages transportation routes between different cities and terminals.

Route information includes:

- Route name.
- Starting city.
- Starting terminal.
- Destination city.
- Destination terminal.
- Total distance.
- Estimated travel duration.
- Route description.

The system also supports route stops through the RouteStop model.

Each route stop can maintain its sequence, associated terminal, estimated arrival offset and stop duration.

### 7. Trip Scheduling

The Scheduling module coordinates transportation trips.

A trip connects three important operational records:

- A bus.
- A driver.
- A route.

Trip information includes:

- Assigned bus.
- Assigned driver.
- Selected route.
- Departure date and time.
- Estimated arrival date and time.
- Trip status.

The application includes scheduling validation to help prevent conflicting assignments involving buses and drivers.

### 8. Seat Management

The system includes bus seat records associated with vehicle seating capacity and layout configuration.

Seat information can be used to organize vehicle seating arrangements and maintain a structured representation of available seats.

### 9. Maintenance Management

The Fleet module also includes maintenance records for buses.

Maintenance information includes:

- Associated bus.
- Service date.
- Maintenance description.
- Maintenance cost.
- Workshop name.
- Resolution status.

This helps maintain a record of vehicle servicing and maintenance activities.

### 10. User and Role Management

TAQIII MOVERS uses a custom Django User Model and a role-based permission structure.

The seeded role structure includes:

| Role | Purpose |
|---|---|
| SUPER_ADMIN | Full system control |
| ADMIN | Administrative operations |
| OPS_MANAGER | Fleet, route, driver and operational management |
| DISPATCHER | Trip scheduling and dispatch operations |
| VIEWER | Read-only access and report viewing |

The permission structure is designed to restrict operational actions according to the assigned role.

### 11. Search and Activity Records

The project includes dedicated core functionality for application-wide search and activity records.

These features support navigation through system information and provide a record of relevant activities.

### 12. Reports

The Reports module provides a central area for operational reporting.

The project includes reporting-related dependencies such as ReportLab and OpenPyXL, which can support PDF and spreadsheet-based report generation where implemented.

---

## 🛠️ Technology Stack

TAQIII MOVERS is built using the following technologies:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| Django REST Framework | API framework dependency |
| SQLite | Default local development database |
| PostgreSQL | Supported alternative database configuration |
| HTML5 | Web page structure |
| CSS3 | Styling and interface presentation |
| JavaScript | Client-side interactions |
| Bootstrap / Custom CSS | Interface styling where used |
| WhiteNoise | Static file serving |
| ReportLab | PDF generation support |
| OpenPyXL | Excel workbook support |
| Pillow | Image processing support |
| Gunicorn | Production WSGI server |
| python-dotenv | Environment variable configuration |

---

## 🏗️ System Architecture

TAQIII MOVERS follows a modular Django application architecture.

The system is organized into multiple Django apps, with each app responsible for a specific operational area.

### Application Structure

```text
TAQIII_MOVERS/
│
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
│
├── taqiii_movers/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── dashboard/
│   ├── views.py
│   └── urls.py
│
├── companies/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── fleet/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── drivers/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── terminals/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── routes/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── scheduling/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── reports/
│   ├── services.py
│   ├── views.py
│   └── urls.py
│
├── core/
│   ├── models.py
│   ├── mixins.py
│   ├── views.py
│   ├── urls.py
│   └── management/
│       └── commands/
│           └── seed_taqiii.py
│
├── templates/
│   ├── base.html
│   ├── dashboard/
│   ├── accounts/
│   ├── companies/
│   ├── fleet/
│   ├── drivers/
│   ├── terminals/
│   ├── routes/
│   ├── scheduling/
│   ├── reports/
│   └── core/
│
└── static/
    ├── css/
    └── img/
```

*Note: This is a simplified representation of the main project structure. It does not list every individual file.*

### Django Application Responsibilities

| Django App | Responsibility |
|---|---|
| accounts | Authentication, users and roles |
| dashboard | Main dashboard |
| companies | Bus company records |
| fleet | Buses, seats and maintenance |
| drivers | Driver information |
| terminals | Terminal management |
| routes | Routes and route stops |
| scheduling | Trip scheduling and trip stops |
| reports | Reporting functionality |
| core | Shared functionality, settings and activity records |

---

## 🗄️ Database Design

The application uses Django ORM to define and manage database records.

The database configuration supports SQLite for local development and PostgreSQL through environment-based settings.

### Main Database Models

| Model | Description |
|---|---|
| User | Custom system user |
| Role | User roles and permission settings |
| BusCompany | Registered bus companies |
| Bus | Vehicle and fleet information |
| BusSeat | Individual bus seat records |
| MaintenanceRecord | Vehicle maintenance history |
| Driver | Driver information |
| Terminal | Transportation terminal records |
| Route | Transportation route information |
| RouteStop | Intermediate route stops |
| Trip | Scheduled transportation trips |
| TripStop | Trip-specific stop information |
| ActivityLog | System activity records |
| SystemSetting | Application-wide settings |

### Database Relationships

The main relationships are organized around transportation operations:

- A bus company can be associated with multiple buses.
- A bus can have multiple seat records.
- A bus can have multiple maintenance records.
- A route can contain multiple route stops.
- A trip is associated with a bus, driver and route.
- Trip stops are associated with their respective trip records.
- Users can be assigned roles with defined permissions.

---

## 💻 Installation and Setup

Follow these instructions to run TAQIII MOVERS on a local Windows computer.

### Prerequisites

Before installation, make sure you have:

- Windows 10 or Windows 11.
- Python 3.10 or later compatible with the installed dependencies.
- pip package manager.
- Git (optional, for repository management).
- Visual Studio Code or another code editor.
- Command Prompt or PowerShell.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/taqiii-movers.git
```

Navigate to the project directory:

```bash
cd taqiii-movers
```

If you downloaded the project as a ZIP file, extract it and open the extracted project folder in Command Prompt.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

This command installs the Python packages required by the application.

### Step 6: Configure Environment Variables

Create a local environment file from the example configuration:

```cmd
copy .env.example .env
```

The `.env` file contains application configuration such as:

- Django secret key.
- Debug mode.
- Allowed hosts.
- Database selection.
- Database credentials.

For local development, the project is configured to use SQLite by default.

**Important:** The example secret key is for development only. Generate a new secret key and configure secure production settings before deployment. Never publish your real `.env` file.

### Step 7: Create Database Migrations

The supplied project package does not include application migration files. Generate the initial migrations:

```bash
python manage.py makemigrations
```

### Step 8: Apply Database Migrations

```bash
python manage.py migrate
```

This initializes the database and creates the required tables.

### Step 9: Load Demo Data

The project includes a custom management command named `seed_taqiii`.

Run:

```bash
python manage.py seed_taqiii
```

This command creates initial application data, including:

- Default role records.
- A default administrative user if one does not already exist.
- Sample bus companies.
- Sample terminals.
- Sample buses.
- Sample drivers.
- Sample routes.
- Sample trip records.
- Initial system settings.

The command is designed to use existing records where applicable rather than creating duplicate records on every run.

### Step 10: Check the Project

```bash
python manage.py check
```

### Step 11: Start the Development Server

```bash
python manage.py runserver
```

### Step 12: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

The TAQIII MOVERS application should now be accessible locally.

---

## 🔐 Default Development Account

The included `seed_taqiii` command creates a default superuser when an admin account does not already exist.

The demo account details are defined in:

```text
core/management/commands/seed_taqiii.py
```

Use the credentials configured in that command for the initial local demonstration.

**Security recommendation:** Change the default password immediately after the first login. Never use the seeded credentials on a public production deployment.

---

## 🗃️ Database Configuration

### SQLite

SQLite is the default database for local development.

It requires no separate database server and is configured automatically when:

```env
USE_POSTGRES=False
```

The database file is created in the project root:

```text
db.sqlite3
```

### PostgreSQL

The project also contains PostgreSQL database configuration.

To use PostgreSQL, update the environment variables:

```env
USE_POSTGRES=True

DB_NAME=taqiii_movers_db
DB_USER=postgres
DB_PASSWORD=your_secure_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Make sure PostgreSQL is installed, running and accessible with the configured credentials before starting the application.

---

## 🎨 User Interface and Design

TAQIII MOVERS uses a branded interface intended to provide a clean and professional administrative experience.

The project includes:

- A shared base template.
- A branded login page.
- Dashboard layout.
- Navigation and sidebar structure.
- Dedicated module pages.
- Reusable form templates.
- Custom CSS styling.
- A dedicated TAQIII MOVERS logo.
- Custom error pages.

The design uses a professional transportation-business identity, with a focus on readability, consistency and easy navigation.

### Branding

The project's visual identity is built around a premium transportation-management theme.

The logo asset is located at:

```text
static/img/taqiii-logo.svg
```

The main theme stylesheet is located at:

```text
static/css/taqiii-theme.css
```

---

## 🧪 Testing and Validation

Before using the system for a demonstration or deployment, run the following checks:

### Django System Check

```bash
python manage.py check
```

### Run Automated Tests

```bash
python manage.py test
```

### Check Database Migrations

```bash
python manage.py showmigrations
```

Testing should cover important workflows, including:

- User authentication.
- Role and permission restrictions.
- Company record creation and updating.
- Bus registration and seat generation.
- Driver record management.
- Terminal and route management.
- Trip creation and scheduling validation.
- Maintenance record management.
- Dashboard data display.
- Report generation where implemented.

---

## 🔒 Security Considerations

Security is an important part of any business management application.

The project uses Django's built-in security and authentication capabilities, including:

- Password hashing through Django authentication.
- CSRF protection middleware.
- Session-based authentication.
- Role-based permission logic.
- Environment-based configuration.
- Django password validation.
- Security-related settings for non-debug configurations.

### Production Security Checklist

Before deploying the application publicly:

1. Set `DEBUG=False`.
2. Generate a strong and unique `SECRET_KEY`.
3. Configure `ALLOWED_HOSTS` with the actual domain.
4. Use HTTPS.
5. Set strong database credentials.
6. Change the seeded administrative password.
7. Never upload `.env` or database files to a public repository.
8. Configure secure static and media file handling.
9. Review access permissions for every role.
10. Configure database backups.
11. Review server permissions and production deployment settings.

The example environment file is intended for local development and must not be treated as a production configuration.

---

## 📁 Important Project Files

| File | Purpose |
|---|---|
| manage.py | Django project management utility |
| requirements.txt | Python dependency list |
| .env.example | Example environment configuration |
| settings.py | Main Django configuration |
| urls.py | Main URL routing |
| models.py | Database model definitions |
| forms.py | Application forms |
| views.py | Request handling and application logic |
| admin.py | Django admin configuration |
| services.py | Reporting-related service logic |
| seed_taqiii.py | Initial demo data command |
| base.html | Shared application layout |
| taqiii-theme.css | Main application theme |
| taqiii-logo.svg | Application logo |

---

## 🚀 Future Development Scope

TAQIII MOVERS is structured to support further development and expansion.

Potential future improvements include:

- Passenger booking management.
- Online ticket reservation.
- Passenger information management.
- Real-time seat availability.
- Online payment integration.
- Ticket generation and printing.
- QR-code-based ticket verification.
- SMS and email notifications.
- Advanced financial reporting.
- Driver attendance management.
- Fuel consumption tracking.
- Advanced vehicle maintenance scheduling.
- GPS-based vehicle tracking.
- Route performance analytics.
- Improved reporting and export options.
- Mobile-friendly passenger booking interface.

These are potential future enhancements and should not be considered implemented features unless they are added and tested in the application.

---

## 🤝 Contribution and Development

Contributions and improvements can help extend the capabilities of TAQIII MOVERS.

A recommended development workflow is:

1. Fork or clone the repository.
2. Create a separate feature branch.
3. Implement the required change.
4. Test the affected functionality.
5. Review the changes.
6. Commit the work with a meaningful message.
7. Submit a pull request.

Example:

```bash
git checkout -b feature/new-module
```

After making changes:

```bash
git add .
git commit -m "Add new management feature"
git push origin feature/new-module
```

Keep the existing project structure and database relationships consistent when adding new modules.

---

## 📌 Project Information

| Detail | Information |
|---|---|
| Project Name | TAQIII MOVERS |
| Project Type | Bus Company Management System |
| Application Type | Web-Based Application |
| Backend Framework | Django |
| Programming Language | Python |
| Database | SQLite / PostgreSQL |
| Architecture | Modular Django Application |
| Interface | Web-Based Administrative Dashboard |
| Development Status | Ongoing Development |
| Repository | Add your GitHub repository URL here |

---

## 👨‍💻 Developer

**Developed by: Rana Taqweem Bari**

Software Engineer | Python and Django Developer | Full Stack Developer

GitHub: https://github.com/ranataqweembari-ux

---

## 📄 License

A license has not yet been specified for this project.

Before making the repository public for reuse or redistribution, add an appropriate license file and update this section accordingly.

---

<p align="center">

**TAQIII MOVERS**

*Driving Better Transportation Management Through Technology.*

</p>

