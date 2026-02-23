# Phone Validation Microservice

## Description

This microservice validates a phone number using the `phonenumbers` library and returns JSON that includes:

- `valid` (boolean)
- `country` (string or null)
- `formatted_number` (string or null, E.164 when requested and valid)

---

## How to Run the Microservice

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the service:

```bash
python service.py
```

Base URL:

- `http://127.0.0.1:5003`

---

## Communication Contract

### How to REQUEST data

- **Method**: `POST`
- **Endpoint**: `/validate`
- **URL**: `http://127.0.0.1:5003/validate`
- **Headers**: `Content-Type: application/json`

Request JSON body:

- `phone_number` (string, required)
- `country_code` (string, optional)
- `format` (boolean, optional; defaults to `false`)

Example request (Python):

```python
import requests

r = requests.post(
    "http://127.0.0.1:5003/validate",
    json={
        "phone_number": "+15417543010",
        "country_code": "US",
        "format": True
    },
    timeout=5
)

print(r.status_code)
print(r.json())
```

### How to RECEIVE data

Status codes:

- `200 OK`: validation result returned as JSON (even if parsing/validation fails internally)
- `400 Bad Request`: missing required input (`phone_number`)

Success response JSON (`200`) example:

```json
{
  "valid": true,
  "formatted_number": "+15417543010",
  "country": "US"
}
```

Notes:

- `formatted_number` is `null` unless `valid=true` AND `format=true`.

Missing required field (`400`) example:

```json
{
  "valid": false,
  "formatted_number": null,
  "country": null,
  "error": "phone_number is required"
}
```

Example receive (Python):

```python
data = r.json()
if r.status_code == 400:
    print("Error:", data.get("error"))
else:
    print("Valid:", data["valid"])
    print("Formatted:", data["formatted_number"])
    print("Country:", data["country"])
```

---

## UML Sequence Diagram (Request/Response)

![UML sequence diagram](diagrams/phone-validation-uml-sequence.png)

---

## Test Program 

Run:

```bash
python test_client.py
```
