# User Profile Card Generator

A simple full-stack web application that allows users to create personalized profile cards by entering their name, biography and profile image URL. It uses a Flask backend to validate submitted data and JavaScript to dynamically generate profile cards.

## Screenshots

### 1. Valid Profile Submission

![Valid Profile](screenshots/valid-submission.png)

### 2. Invalid Profile Submission

![Invalid Profile](screenshots/invalid-submission.png)

## Built With

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Fetch API
- JSON

## Features

- User profile form with name, bio and image URL.
- Backend validation using Flask.
- POST request with JSON data.
- Name validation (maximum 60 characters).
- Bio validation (maximum 280 characters).
- Image URL validation (HTTPS only).
- Dynamic profile card generation.
- Safe text rendering using `textContent`.
- Clear error messages for invalid submissions.
- Bio character counter.

## Run It on Your Computer

**Requirements:** Python 3.10 or newer.

### Windows (PowerShell)

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Run the following commands:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r starter\requirements.txt
.venv\Scripts\python starter\app.py
```

Open http://127.0.0.1:5000 in your browser.

## API

| Method | Path | Description |
|---|---|---|
| POST | `/profile` | Validates profile data and returns JSON response. |

### Validation Rules

- Name is required and limited to 60 characters.
- Bio is required and limited to 280 characters.
- Image URL is required, limited to 500 characters and must start with `https://`.
- Invalid input returns HTTP 400 with error messages.

## How I Tested It

I tested the application using the provided `check_profile.py` script.

Run the Flask server in one terminal and execute this command in another terminal:

```powershell
.venv\Scripts\python check_profile.py
```

**Test Results:**

- Total test cases: 23
- Passed: 23
- Failed: 0

I also tested HTML input such as `<b>hi</b>` to verify that user-entered HTML is displayed as plain text instead of being interpreted by the browser.

## Project Structure

```text
virtualworks-full-stack-development-task-2/
│
├── starter/
│   ├── app.py
│   ├── requirements.txt
│   └── static/
│       ├── index.html
│       ├── app.js
│       └── style.css
│
├── screenshots/
│   ├── valid-submission.png
│   └── invalid-submission.png
│
├── check_profile.py
├── test_inputs.json
├── api_contract.md
└── README.md
```

## What I Learned

- Building backend applications using Flask.
- Creating REST API endpoints.
- Sending JSON data using JavaScript Fetch API.
- Implementing server-side input validation.
- Connecting frontend forms with backend APIs.
- Dynamically creating HTML elements using JavaScript.
- Displaying user input safely using `textContent`.
- Testing API endpoints and handling HTTP errors.
- Organizing and documenting a full-stack project.

## Credits

- Starter project and API testing materials: VirtualWorks.
- Practice avatar images: VirtualWorks avatar URLs.
- Documentation: MDN Web Docs and OWASP XSS Prevention Cheat Sheet.