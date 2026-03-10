# Search

Find drugs quickly using the search functionality.

## Basic Search

1. Enter a search term in the search box on the homepage
2. The drug list will automatically filter as you type
3. Search matches both drug names and generic names

## Search Tips

- Search is case-insensitive
- Partial matches are supported
- Clear the search box to see all drugs again

## Advanced Search (API)

For programmatic access, you can use the API with query parameters:

```bash
curl "http://localhost:8000/api/drugs/?limit=10"
```
