# Testing

The Ximelagatran Drug Information System includes comprehensive test coverage.

## Running Tests

### All Tests

```bash
pytest
```

### With Coverage

```bash
pytest --cov=app --cov-report=html
```

### Specific Test File

```bash
pytest test_app.py
```

### Verbose Output

```bash
pytest -v
```

## Test Structure

Tests are organized by functionality:

- **Health Check**: Basic application health
- **User Management**: Registration, login, user operations
- **Drug Operations**: CRUD operations for drugs
- **HTML Pages**: Template rendering

## Writing Tests

Example test pattern:

```python
def test_example(setup_db):
    # Arrange
    data = {"key": "value"}
    
    # Act
    response = client.post("/endpoint", data=data)
    
    # Assert
    assert response.status_code == 200
    assert "expected" in response.json()
```
