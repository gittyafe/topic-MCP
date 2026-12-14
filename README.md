                                                                                                                                                      מיכל חיימוביץ && גיטי יפה

AI Question Generator & Evaluator (Hebrew / עברית)
        מערכת מבוססת בינה מלאכותית המקבלת נושא ללמידה, מייצרת עבורו שלוש שאלות ברמות קושי עולות (קל, בינוני, קשה), ומאפשרת למשתמש להזין תשובות. המערכת בודקת את התשובות ומחזירה ציון (0-10) ומשוב מפורט ומנומק.

                                                                                                                                                        ספריות וטכנולוגיות
                                                                                                                                                        צד שרת (Backend):

FastAPI: תשתית להקמת שרת ה-API בצורה מהירה ויעילה.

google-genai: ספריית ההתממשקות הרשמית למודלים של Google Gemini (בפרויקט זה נעשה שימוש ב-gemini-2.5-flash).

slowapi: מנגנון הגבלת קצב (Rate Limiting) כדי למנוע עומס על השרת (מוגדר ל-5 בקשות בדקה).

python-dotenv: לטעינת משתני סביבה (כגון מפתח ה-API) מתוך קובץ .env בצורה מאובטחת.

                                                                                                                                                      צד לקוח (Frontend):

streamlit: ספרייה ליצירת ממשק משתמש (UI) אינטראקטיבי מבוסס Python.

requests: ספרייה לשליחת בקשות HTTP מצד הלקוח אל שרת ה-FastAPI.

                                                                                                                      הוראות הרצה
                                                                                                                      התקנת תלויות:
                                                                                                                    פתח את הטרמינל והרץ את הפקודה הבאה כדי להתקין את כל הספריות הנדרשות:

Bash
pip install fastapi uvicorn google-genai slowapi python-dotenv streamlit requests
                                                                                                      הגדרת משתני סביבה:
                                                                                                      צור קובץ בשם .env בתיקיית הפרויקט והוסף לתוכו את מפתח ה-API של גוגל:

                                                                                                      קטע קוד
GEMINI_KEY=your_api_key_here
                                                                                                      הפעלת השרת (Backend):
                                                                                                      בטרמינל, הרץ את שרת ה-FastAPI (יש לוודא שאתה בתיקייה בה נמצא הקובץ backend.py):

Bash
uvicorn backend:app --reload
                                                                                                                                השרת ירוץ על פורט 8000 (http://127.0.0.1:8000).

                                                                                                                                                  הפעלת ממשק המשתמש (Frontend):
                                                                                                                                  פתח חלון טרמינל חדש והרץ את אפליקציית ה-Streamlit:

Bash
streamlit run frontend.py
                                                                                                                                              הדפדפן ייפתח אוטומטית עם ממשק המשתמש.

AI Question Generator & Evaluator (English)
An AI-powered system that accepts a study topic, generates three questions at progressive difficulty levels (easy, medium, hard), and allows the user to submit answers. The system then evaluates the answers, returning a score (0-10) alongside detailed, structured feedback.

Libraries and Technologies
Backend:

FastAPI: Framework for building the API server efficiently.

google-genai: The official client library for interacting with Google's Gemini models (utilizing gemini-2.5-flash).

slowapi: Rate limiting mechanism to protect the server from abuse (configured to 5 requests per minute).

python-dotenv: Loads environment variables (like the API key) securely from a .env file.

Frontend:

streamlit: Framework for quickly building the interactive Python-based User Interface.

requests: Used by the frontend to send HTTP REST requests to the FastAPI backend.

How to Run
Install Dependencies:
Open your terminal and run the following command to install the required libraries:

Bash
pip install fastapi uvicorn google-genai slowapi python-dotenv streamlit requests
Environment Setup:
Create a .env file in the root directory of your project and add your Google API key:

קטע קוד
GEMINI_KEY=your_api_key_here
Run the Backend Server:
In your terminal, start the FastAPI server (assuming the file is named backend.py):

Bash
uvicorn backend:app --reload
The server will run on port 8000 (http://127.0.0.1:8000).

Run the Frontend UI:
Open a new terminal window and start the Streamlit application (assuming the file is named frontend.py):

Bash
streamlit run frontend.py
A browser window will open automatically displaying the UI.

## MCP Server (use the quiz from AI agents)

The quiz is also available as an **MCP server**, so AI agents such as Claude Code or Claude Desktop can call it as tools:

- `create_quiz(topic)` – generates three questions (easy, medium, hard) about a topic.
- `grade_answer(question, answer)` – returns a 0–10 score and detailed feedback.

The shared logic lives in `quiz_core.py` and is used by both the FastAPI backend (`app.py`) and the MCP server (`mcp_server.py`). It also tracks token costs and stops when the budget is reached.

Run it with the MCP Inspector:

```bash
pip install -r requirements.txt
mcp dev mcp_server.py
```

Add it to Claude Code:

```bash
claude mcp add quiz -- python /full/path/to/mcp_server.py
```

Then ask the agent, for example: "Make me a quiz on recursion and grade my answer".
