import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import app, Base, get_db, get_password_hash

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override the get_db dependency
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Create test client
client = TestClient(app)

# Create tables for testing
Base.metadata.create_all(bind=engine)

# Fixture to setup database
@pytest.fixture(scope="function")
def setup_db():
    # Tables already created at module level, just clean up after each test
    yield
    # Clean up data but keep tables
    from sqlalchemy import delete
    from app import User, Drug
    with engine.connect() as conn:
        conn.execute(delete(Drug))
        conn.execute(delete(User))
        conn.commit()

# Test health check
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

# Test user registration
def test_create_user(setup_db):
    response = client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword",
            "full_name": "Test User"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "User created successfully"
    assert "user_id" in data

def test_create_duplicate_user(setup_db):
    # Create first user
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    # Try to create duplicate
    response = client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test2@example.com",
            "password": "testpassword"
        }
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]

# Test login
def test_login(setup_db):
    # Create user first
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    # Login
    response = client.post(
        "/token",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_invalid_credentials(setup_db):
    response = client.post(
        "/token",
        data={
            "username": "nonexistent",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401

# Test drug operations
def test_create_drug(setup_db):
    # Create user and login
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    login_response = client.post(
        "/token",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )
    token = login_response.json()["access_token"]
    
    # Create drug
    response = client.post(
        "/api/drugs/",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "name": "Ximelagatran",
            "generic_name": "Ximelagatran",
            "brand_name": "Exanta",
            "description": "A direct thrombin inhibitor",
            "chemical_formula": "C24H35N5O5",
            "molecular_weight": 473.57
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "drug_id" in data

def test_list_drugs(setup_db):
    response = client.get("/api/drugs/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_drug(setup_db):
    # Create user and login
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    login_response = client.post(
        "/token",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )
    token = login_response.json()["access_token"]
    
    # Create drug
    create_response = client.post(
        "/api/drugs/",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "name": "Ximelagatran",
            "generic_name": "Ximelagatran"
        }
    )
    drug_id = create_response.json()["drug_id"]
    
    # Get drug
    response = client.get(f"/api/drugs/{drug_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Ximelagatran"

def test_update_drug(setup_db):
    # Create user and login
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    login_response = client.post(
        "/token",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )
    token = login_response.json()["access_token"]
    
    # Create drug
    create_response = client.post(
        "/api/drugs/",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "name": "Ximelagatran",
            "generic_name": "Ximelagatran"
        }
    )
    drug_id = create_response.json()["drug_id"]
    
    # Update drug
    response = client.put(
        f"/api/drugs/{drug_id}",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "name": "Updated Ximelagatran"
        }
    )
    assert response.status_code == 200

def test_delete_drug(setup_db):
    # Create user and login
    client.post(
        "/api/users/",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword"
        }
    )
    
    login_response = client.post(
        "/token",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )
    token = login_response.json()["access_token"]
    
    # Create drug
    create_response = client.post(
        "/api/drugs/",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "name": "Ximelagatran",
            "generic_name": "Ximelagatran"
        }
    )
    drug_id = create_response.json()["drug_id"]
    
    # Delete drug
    response = client.delete(
        f"/api/drugs/{drug_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    
    # Verify deletion
    get_response = client.get(f"/api/drugs/{drug_id}")
    assert get_response.status_code == 404

# Test HTML pages
def test_index_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "Ximelagatran" in response.text

def test_login_page():
    response = client.get("/login")
    assert response.status_code == 200
    assert "Login" in response.text

def test_signup_page():
    response = client.get("/signup")
    assert response.status_code == 200
    assert "Create Account" in response.text

def test_drug_form_page():
    response = client.get("/drugs/new")
    assert response.status_code == 200
    assert "Add New Drug" in response.text
