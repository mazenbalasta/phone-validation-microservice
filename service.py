from flask import Flask, request, jsonify
import phonenumbers

app = Flask(__name__)

@app.post("/validate")
def validate():
    data = request.get_json(silent=True) or {}

    phone_number = data.get("phone_number")
    country_code = data.get("country_code")
    format_flag = data.get("format", False)

    if not phone_number:
        return jsonify({
            "valid": False,
            "formatted_number": None,
            "country": None,
            "error": "phone_number is required"
        }), 400

    try:
        parsed = phonenumbers.parse(phone_number, country_code)

        is_valid = phonenumbers.is_valid_number(parsed)
        region = phonenumbers.region_code_for_number(parsed)

        formatted = None
        if is_valid and format_flag:
            formatted = phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164
            )

        return jsonify({
            "valid": is_valid,
            "formatted_number": formatted,
            "country": region
        })

    except Exception:
        return jsonify({
            "valid": False,
            "formatted_number": None,
            "country": None
        }), 200


if __name__ == "__main__":
    print("Phone Validation Microservice running on http://localhost:5003")
    app.run(host="127.0.0.1", port=5003)
