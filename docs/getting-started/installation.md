# Installation

This guide will walk you through installing and setting up the Ximelagatran Drug Information System.

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Docker and Docker Compose (optional, for containerized deployment)

## Local Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ximelagatran.git
cd ximelagatran
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./ximelagatran.db
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run the Application

```bash
uvicorn app:app --reload
```

The application will be available at `http://localhost:8000`.

## Docker Installation

### Using Docker Compose

```bash
docker-compose up -d
```

This will start the application on port 8000.

### With Nginx (Production)

```bash
docker-compose --profile with-nginx up -d
```

This configuration includes an Nginx reverse proxy on port 80.

## Verifying Installation

Once installed, verify the application is running:

```bash
curl http://localhost:8000/health
```

You should see a JSON response indicating the system is healthy.
