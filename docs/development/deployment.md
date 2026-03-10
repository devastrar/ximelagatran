# Deployment

Guide for deploying the Ximelagatran Drug Information System.

## Docker Deployment

### Production Build

```bash
docker build -t ximelagatran:latest .
docker run -d \
  -p 8000:8000 \
  -e SECRET_KEY=your-production-secret \
  -v $(pwd)/data:/app/data \
  ximelagatran:latest
```

### Docker Compose

```bash
docker-compose up -d
```

## Environment Variables

Ensure these are set in production:

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Strong random string |
| `DATABASE_URL` | Database connection |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime |

## Security Checklist

- [ ] Change default SECRET_KEY
- [ ] Use HTTPS
- [ ] Set up proper firewall rules
- [ ] Regular backups of database
- [ ] Monitor logs for suspicious activity
