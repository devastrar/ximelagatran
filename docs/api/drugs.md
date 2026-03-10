# Drugs API

Manage drug information through the Drugs API.

## List Drugs

Retrieve a list of all drugs in the database.

### Request

```http
GET /api/drugs/?skip=0&limit=100
```

### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| skip | integer | No | Number of records to skip (default: 0) |
| limit | integer | No | Maximum records to return (default: 100) |

### Response

```json
[
  {
    "id": 1,
    "name": "Ximelagatran",
    "generic_name": "Ximelagatran",
    "brand_name": "Exanta",
    "description": "A direct thrombin inhibitor",
    "created_at": "2024-01-01T00:00:00"
  }
]
```

## Get Drug

Retrieve detailed information about a specific drug.

### Request

```http
GET /api/drugs/{drug_id}
```

### Response

```json
{
  "id": 1,
  "name": "Ximelagatran",
  "generic_name": "Ximelagatran",
  "brand_name": "Exanta",
  "description": "A direct thrombin inhibitor",
  "mechanism_of_action": "Inhibits thrombin directly",
  "indications": "Prevention of thromboembolic events",
  "dosage": "24mg twice daily",
  "side_effects": "Liver enzyme elevation",
  "contraindications": "Active bleeding",
  "drug_interactions": "Other anticoagulants",
  "molecular_weight": 473.57,
  "chemical_formula": "C24H35N5O5",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

## Create Drug

Create a new drug record. Requires authentication.

### Request

```http
POST /api/drugs/
Authorization: Bearer YOUR_TOKEN
Content-Type: application/x-www-form-urlencoded
```

### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| name | string | Yes | Drug name |
| generic_name | string | Yes | Generic name |
| brand_name | string | No | Brand name |
| description | string | No | Description |
| mechanism_of_action | string | No | How the drug works |
| indications | string | No | Medical conditions treated |
| dosage | string | No | Dosage information |
| side_effects | string | No | Known side effects |
| contraindications | string | No | When not to use |
| drug_interactions | string | No | Known interactions |
| molecular_weight | float | No | Molecular weight |
| chemical_formula | string | No | Chemical formula |

## Update Drug

Update an existing drug record. Requires authentication.

### Request

```http
PUT /api/drugs/{drug_id}
Authorization: Bearer YOUR_TOKEN
Content-Type: application/x-www-form-urlencoded
```

## Delete Drug

Delete a drug record. Requires authentication.

### Request

```http
DELETE /api/drugs/{drug_id}
Authorization: Bearer YOUR_TOKEN
```
