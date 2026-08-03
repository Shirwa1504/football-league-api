# Football League Management System API

A Python-based Football League Management System built using **FastAPI** and **PostgreSQL**. The project began as a command-line application and was later extended into a fully functional REST API, demonstrating the evolution from a local application to a backend service.

## Features

### Command Line Application

* Add a new player
* View all players
* Search for a player by ID
* Update player information
* Transfer players between teams
* Delete players
* View league statistics

  * Total players
  * Average player age
  * Youngest player
  * Oldest player

### REST API

* Retrieve all players
* Retrieve a player by ID
* Create a new player
* Update an existing player (PUT)
* Partially update a player (PATCH)
* Delete a player

## Technology Stack

* Python 3
* FastAPI
* PostgreSQL
* psycopg2
* Pydantic
* Uvicorn
* python-dotenv

## Project Structure

```text
football-league-api/
│
├── api.py                 # FastAPI application
├── database.py            # Database connection
├── league_manager.py      # Business logic
├── player.py              # Player class
├── team.py                # Team class
├── schemas.py             # Pydantic request/response models
├── main.py                # Command-line application
├── requirements.txt
├── tests/
├── practice/
├── .gitignore
└── README.md
```

## Database

The project uses PostgreSQL for persistent storage.

Connection settings are loaded from environment variables using a `.env` file.

Example:

```text
DB_NAME=football_league
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd football-league-api
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

Linux / WSL:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Command-Line Application

```bash
python3 main.py
```

## Running the FastAPI Application

```bash
uvicorn api:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive Swagger documentation:

```text
http://localhost:8000/docs
```

Alternative ReDoc documentation:

```text
http://localhost:8000/redoc
```

## API Endpoints

| Method | Endpoint               | Description                |
| ------ | ---------------------- | -------------------------- |
| GET    | `/players`             | Retrieve all players       |
| GET    | `/players/{player_id}` | Retrieve a single player   |
| POST   | `/players`             | Create a new player        |
| PUT    | `/players/{player_id}` | Replace an existing player |
| PATCH  | `/players/{player_id}` | Partially update a player  |
| DELETE | `/players/{player_id}` | Delete a player            |

## Validation

The API performs validation at two levels:

### FastAPI / Pydantic

* Request body validation
* Data type validation
* Required field validation

### Business Logic (LeagueManager)

* Duplicate player ID detection
* Valid team verification
* Age validation
* Kit number validation
* Empty field validation
* Business rule enforcement

## Future Improvements

Planned enhancements include:

* Authentication using JWT
* SQLAlchemy ORM
* Pagination
* Filtering and sorting
* Dependency Injection
* Docker support
* Deployment to Google Cloud Platform
* Cloud SQL integration
* CI/CD pipeline
* Additional automated tests

## Learning Objectives

This project demonstrates practical experience with:

* Object-Oriented Programming
* REST API development
* FastAPI
* PostgreSQL integration
* CRUD operations
* Request and response validation
* Environment variable configuration
* Layered backend architecture

## Author

**Ashirwad Sarmah**
