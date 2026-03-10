# Configuration

The Ximelagatran Drug Information System can be configured through environment variables or configuration files.

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | JWT secret key | `your-secret-key-change-in-production` |
| `DATABASE_URL` | Database connection URL | `sqlite:///./ximelagatran.db` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT token expiration time | `30` |

## Configuration Files

The application supports both YAML and TOML configuration formats.

### config.yaml

```yaml
app:
  name: "Ximelagatran Drug Information System"
  version: "1.0.0"
  debug: false

database:
  url: "sqlite:///./ximelagatran.db"
  pool_size: 5

security:
  secret_key: "your-secret-key"
  access_token_expire_minutes: 30
```

### config.toml

```toml
[app]
name = "Ximelagatran Drug Information System"
version = "1.0.0"
debug = false

[database]
url = "sqlite:///./ximelagatran.db"
pool_size = 5

[security]
secret_key = "your-secret-key"
access_token_expire_minutes = 30
```

## Security Considerations

!!! warning "Important"
    Always change the default `SECRET_KEY` in production environments. Use a strong, randomly generated key.

To generate a secure secret key:

```bash
openssl rand -hex 32
```
