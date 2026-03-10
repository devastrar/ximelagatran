# Quick Start

Get up and running with the Ximelagatran Drug Information System in minutes.

## Step 1: Start the Application

```bash
uvicorn app:app --reload
```

## Step 2: Create an Account

1. Navigate to `http://localhost:8000/signup`
2. Fill in your username, email, and password
3. Click "Create Account"

## Step 3: Login

1. Go to `http://localhost:8000/login`
2. Enter your credentials
3. Click "Login"

## Step 4: Add a Drug

1. Click "Add New Drug" on the homepage
2. Fill in the drug information:
   - Name (required)
   - Generic Name (required)
   - Brand Name (optional)
   - Description
   - Mechanism of Action
   - Indications
   - Dosage
   - Side Effects
   - Contraindications
   - Drug Interactions
   - Chemical Formula
   - Molecular Weight
3. Click "Create Drug"

## Step 5: Browse and Search

- View all drugs on the homepage
- Use the search bar to find specific drugs
- Click on any drug card to view detailed information

## API Usage

### Authentication

```bash
# Get access token
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=your_username&password=your_password"
```

### Create a Drug

```bash
curl -X POST "http://localhost:8000/api/drugs/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "name=Ximelagatran&generic_name=Ximelagatran"
```

### List All Drugs

```bash
curl "http://localhost:8000/api/drugs/"
```
