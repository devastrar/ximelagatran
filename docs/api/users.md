# Users API

Manage user accounts through the Users API.

## Create User

Register a new user account.

### Request

```http
POST /api/users/
Content-Type: application/x-www-form-urlencoded
```

### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| username | string | Yes | Unique username (3-50 characters) |
| email | string | Yes | Valid email address |
| password | string | Yes | Password (minimum 8 characters) |
| full_name | string | No | User's full name |

### Example

```bash
curl -X POST "http://localhost:8000/api/users/" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=newuser&email=user@example.com&password=securepassword&full_name=John Doe"
```

### Response

```json
{
  "message": "User created successfully",
  "user_id": 1
}
```

## Get Current User

Retrieve information about the currently authenticated user.

### Request

```http
GET /api/users/me
Authorization: Bearer YOUR_TOKEN
```

### Response

```json
{
  "id": 1,
  "username": "testuser",
  "email": "user@example.com",
  "full_name": "John Doe",
  "is_active": true
}
```
