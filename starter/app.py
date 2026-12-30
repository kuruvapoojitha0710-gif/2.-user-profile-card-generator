
r"""Profile Card Generator (starter)."""

import os

from flask import Flask, jsonify, request

MAX_NAME = 60
MAX_BIO = 280
MAX_URL = 500

app = Flask(__name__)


@app.get("/")
def home():
    return app.send_static_file("index.html")


def validate(data):
    """Validate profile data and return profile and errors."""

    if not isinstance(data, dict):
        return None, {
            "form": "Send the profile as a JSON object."
        }

    errors = {}
    profile = {}

    # Step 1: Validate each field
    for field in ("name", "bio", "image_url"):

        value = data.get(field)

        # Check whether the value is a string
        if not isinstance(value, str):
            errors[field] = "This field must be a string."
            continue

        # Remove spaces from beginning and end
        value = value.strip()

        # Check whether the field is empty
        if not value:
            errors[field] = "This field is required."
            continue

        # Store cleaned value
        profile[field] = value

    # Step 2: Check maximum lengths
    if "name" in profile and len(profile["name"]) > MAX_NAME:
        errors["name"] = "Name must not exceed 60 characters."

    if "bio" in profile and len(profile["bio"]) > MAX_BIO:
        errors["bio"] = "Bio must not exceed 280 characters."

    if "image_url" in profile and len(profile["image_url"]) > MAX_URL:
        errors["image_url"] = "Image URL must not exceed 500 characters."

    # Step 3: Check HTTPS URL
    if "image_url" in profile:
        if not profile["image_url"].startswith("https://"):
            errors["image_url"] = "Image URL must start with https://"

    return profile, errors


@app.post("/profile")
def create_profile():

    profile, errors = validate(request.get_json(silent=True))

    # Return error if validation fails
    if errors:
        return jsonify({"errors": errors}), 400

    # Return validated profile
    return jsonify(profile), 200


if __name__ == "__main__":
    app.run(
        debug=True,
        port=int(os.environ.get("PORT", "5000"))
    )
