
# Social Media Content Analyzer

## Features
- Upload PDF and Image files
- Extract text using PDF parsing and OCR
- Generate engagement improvement suggestions

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Run locally:
   python app.py

3. Deploy on Render:
   - Connect GitHub repo
   - Add Build Command: pip install -r requirements.txt
   - Add Start Command: gunicorn app:app

## Project Description

This project implements a Social Media Content Analyzer web application using Flask and Python. The application allows users to upload PDF and image files through a simple drag-and-drop interface. PDF files are processed using pdfplumber to extract formatted text, while image files are handled using pytesseract OCR for text recognition.
After extracting text, a rule-based content analysis engine evaluates engagement quality. The system checks for content length, presence of hashtags, call-to-action phrases, and interactive elements such as questions. Based on these checks, the application provides actionable suggestions to improve social media engagement.
The application includes basic error handling, file validation, and loading states for better user experience. The project follows clean code principles and modular design for maintainability.
The solution demonstrates backend development, file handling, OCR integration, and simple NLP-based content analysis within the given time constraints.
