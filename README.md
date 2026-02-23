# Phone Validation Microservice

## Description

This microservice validates phone numbers using Google's phonenumbers library.

It checks:
- Whether the number is valid
- The country/region
- Formats the number in E.164 format

This service uses a REST API and returns JSON data.

---

## How to Run the Microservice

1. Install requirements:
   pip install -r requirements.txt

2. Start the service:
   python service.py

The service runs at:
http://localhost:5003

---

## How to REQUEST Data

Send an HTTP POST request to:

**Method**: `POST`  
**Endpoint**: `http://localhost:5003/validate`  
**Headers**: `Content-Type: application/json`

### Required Parameters (JSON body):

- `phone_number` (string, required)
- `country_code` (string, optional)
- `format` (boolean, optional; defaults to `false`)

### Example Request (Python):

```python
import requests

response = requests.post(
    "http://localhost:5003/validate",
    json={
        "phone_number": "+15417543010",
        "country_code": "US",
        "format": True
    }
)

print(response.json())
```

---

## How to RECEIVE Data

### Status Codes

- `200 OK`: Request processed. Response contains validation results.
- `400 Bad Request`: Missing required input (e.g., `phone_number` not provided).

### Success Response (JSON)

Example:

```json
{
  "valid": true,
  "formatted_number": "+15417543010",
  "country": "US"
}
```

Fields:

- `valid` (boolean): whether the number is valid
- `formatted_number` (string or null): E.164 formatted number when `valid=true` and `format=true`; otherwise `null`
- `country` (string or null): detected region code (e.g., `"US"`)

### Error Response (JSON)

Missing required field example (`400`):

```json
{
  "valid": false,
  "formatted_number": null,
  "country": null,
  "error": "phone_number is required"
}
```

Parse/validation failure example (`200`):

```json
{
  "valid": false,
  "formatted_number": null,
  "country": null
}
```

### Example Receive (Python)

```python
data = response.json()
if response.status_code == 400:
    print("Error:", data.get("error"))
else:
    print("Valid:", data["valid"])
    print("Formatted:", data["formatted_number"])
    print("Country:", data["country"])
```

---

## UML Sequence Diagram (Request/Response)

![UML sequence diagram](diagrams/phone-validation-uml-sequence.png)

<details>
<summary>Mermaid source (editable)</summary>

```mermaid
sequenceDiagram
  participant Client as Client/Test Program
  participant Svc as Phone Validation Microservice (Flask)
  participant Lib as phonenumbers

  Client->>Svc: POST /validate (JSON body)
  alt phone_number missing
    Svc-->>Client: 400 JSON (error + null fields)
  else phone_number present
    Svc->>Lib: parse(phone_number, country_code)
    Svc->>Lib: is_valid_number(parsed)
    Svc->>Lib: region_code_for_number(parsed)
    opt valid && format==true
      Svc->>Lib: format_number(parsed, E164)
    end
    Svc-->>Client: 200 JSON (valid, formatted_number?, country)
  end
```

</details>
