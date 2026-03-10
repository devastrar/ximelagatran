# Authentication API

The Ximelagatran Drug Information System uses JWT (JSON Web Tokens) for authentication.

## Login

Obtain an access token by providing valid credentials.

### Request

```http
POST /token
Content-Type: application/x-www-form-urlencoded
```

### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| username | string | Yes | User's username |
| password | string | Yes | User's password |

### Example

```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpassword"
```

### Response

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

## Using the Token

Include the token in the Authorization header for protected endpoints:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Token Expiration

Access tokens expire after 30 minutes (configurable). After expiration, you must login again to obtain a new token.
