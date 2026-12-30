# User Profile Card Generator

A simple full-stack web application that allows users to create profile cards by entering their name, bio, and profile image URL. The application validates user input and displays a profile card instantly.

## Screenshots

### Valid Profile
![Valid Profile](Screenshots/valid-submission.png)

### Invalid Profile
![Invalid Profile](Screenshots/Invalid-submission.png)

## Built With

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Fetch API
- JSON

## Features

- Create profile cards dynamically.
- Enter name, bio, and profile image URL.
- Validate user input on the backend.
- Display validation errors.
- Show a live bio character counter.
- Safely render user-provided text.
- Handle invalid image URLs.

## Validation Rules

- Name is required and limited to 60 characters.
- Bio is required and limited to 280 characters.
- Image URL is required and must start with `https://`.
- Invalid input returns appropriate error messages.

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/kuruvapo ojitha0710-gif/2.-user-profile-card-generator.git
```

### 2. Open the project folder

```bash
cd 2.-user-profile-card-generator
```

### 3. Install dependencies

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Install requirements:

```bash
pip install -r starter/requirements.txt
```

### 4. Run the application

```bash
python starter/app.py
```

### 5. Open in browser

Visit:

`http://127.0.0.1:5000`

## API Endpoint

**POST `/profile`**

Accepts profile details in JSON format.

Example:

```json
{
  "name": "Poojitha Kuruva",
  "bio": "Learning Python and Flask",
  "image_url": "https://example.com/avatar.jpg"
}
```

## Testing

Run the provided test script while the Flask server is running:

```bash
python check_profile.py
```

**Test Result:** 23 passed, 0 failed.

## What I Learned

- Building backend applications using Flask.
- Creating REST API endpoints.
- Connecting frontend and backend using Fetch API.
- Handling JSON requests and responses.
- Implementing input validation.
- Safely displaying user-generated content.
- Using Git and GitHub for version control.

## Credits

Developed as part of the VirtualWorks Full Stack Development Internship – Task 2.