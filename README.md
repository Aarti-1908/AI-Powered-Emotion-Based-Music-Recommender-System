# AI-Powered Emotion-Based Music Recommender System

A beginner-friendly web application that estimates a user's mood from a typed sentence and recommends songs for that mood.

## Features
- Enter a sentence describing how you feel.
- Simple keyword-based mood estimation (happy, sad, angry, relaxed, stressed, or neutral).
- Music recommendations based on the estimated mood.
- Optional voice-to-text input in browsers that support Web Speech API.
- Responsive HTML/CSS interface.

## Technologies
- Python
- Flask
- HTML
- CSS
- JavaScript

## Requirements
- Python 3.9 or later
- pip

## Run locally

1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open a terminal in that folder.
4. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   ```

5. Activate it:

   **Windows PowerShell**
   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   **Windows CMD**
   ```cmd
   venv\\Scripts\\activate
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the app:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   http://127.0.0.1:5000

## Example
Input: `I feel happy and excited today`

Expected mood: `happy`

The app displays a list of songs for that mood.

## GitHub upload
1. Create a new public repository on GitHub, for example `emotion-based-music-recommender`.
2. Extract this ZIP.
3. Upload the project files and folders to the repository.
4. Do not upload your `venv` folder.

## Project limitation
This is an educational prototype. It estimates mood using simple word matching; it does not perform real facial-expression recognition or voice-tone emotion recognition. The voice button converts speech to text in supported browsers, and the text is then analyzed. Recommendations are sample data, not live streaming links.
