# VIVA – Voice Interactive Virtual Interview Assistant

**Team:** Twin_Stack (Tanvi T. Joshi & Mayuri R. Gandhi)  
**Institution:** MES's Institute of Management and Career Courses (IMCC), Pune  

## Overview
VIVA is an AI-powered, voice-first mock interview platform that scans a student's PDF resume, conducts a 10-question voice interview within a 15-minute limit, and evaluates answers across six weighted criteria.

## Tech Stack
- **Backend:** Python, FastAPI, Google Gemini API (`gemini-3.5-flash-lite`)
- **Database:** MySQL (`resume` schema with 10-day automatic data retention)
- **Frontend:** HTML5, CSS3, JavaScript, Browser Web Speech API

## How to Run
1. Install dependencies: `pip install fastapi uvicorn mysql-connector-python pypdf python-multipart google-genai email-validator python-dotenv`
2. Add `GEMINI_API_KEY=your_key` inside `.env`
3. Start server: `uvicorn main:app --reload`
4. Open `frontend/login.html` in Google Chrome.
