# Google Cloud Summit '26 - Technical Conference Website

A 1-day technical conference website generated with a Python/Flask backend and a vibrant, modern HTML/CSS/JS frontend.

## Features
- **Dynamic Schedule:** Displays an 8-talk agenda plus a lunch break.
- **Search & Filtering:** Real-time search by talk title, speaker name, or category.
- **Modern UI:** Vibrant, responsive design using Google's signature colors, dynamic layout, and custom typography (Inter & Outfit).
- **Dummy Data:** Pre-populated with dummy data relevant to Google Cloud Technologies.

## Prerequisites
- Python 3.8 or higher.

## Setup & Run Instructions
1. Open up your terminal in this directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask server:
   ```bash
   python app.py
   ```
4. Open a browser and navigate to the address shown in your terminal (usually `http://127.0.0.1:5000/`).

## How to Make Further Changes
- **Modify Schedule/Events:** Edit the `talks` and `speakers` lists in `app.py`. The dummy events are hardcoded there.
- **Update Aesthetics & Styles:** Edit `static/css/style.css`. It uses pure CSS with root variables.
- **Update Frontend Logic (Search):** Modify `static/js/main.js`. It fetches data dynamically and handles search inputs.
- **Change Template HTML:** Modify `templates/index.html` to add new sections to the page.
