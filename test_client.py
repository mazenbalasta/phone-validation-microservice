import requests

URL = "http://127.0.0.1:5003/validate"

def send(payload):
    print("\nSending request to:", URL)
    print("Payload:", payload)
    r = requests.post(URL, json=payload, timeout=5)
    print("Status code:", r.status_code)
    print("Response JSON:", r.json())

def main():
    print("Test client starting...")

    valid_payload = {
        "phone_number": "+15417543010",
        "country_code": "US",
        "format": True
    }

    try:
        send(valid_payload)
        send({"country_code": "US", "format": True})
    except Exception as e:
        print("Request failed:", e)

if __name__ == "__main__":
    main()
