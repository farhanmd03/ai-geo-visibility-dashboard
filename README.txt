# AI Visibility Intelligence Platform
## JIS IdeaJam 2026 — PS-22

---

## STEP 1 — Install Python
Go to https://python.org → Download Python 3.10 or newer
During install: CHECK THE BOX that says "Add Python to PATH"

---

## STEP 2 — Install VS Code
Go to https://code.visualstudio.com → Download and install

---

## STEP 3 — Open this project in VS Code
File → Open Folder → Select this folder (ai_visibility_platform)

---

## STEP 4 — Open Terminal inside VS Code
View → Terminal (or press Ctrl + ` )

---

## STEP 5 — Install all required libraries
Copy and paste this ONE command into the terminal and press Enter:

    pip install streamlit google-generativeai vaderSentiment fuzzywuzzy python-Levenshtein

Wait for all libraries to finish installing (takes 1-2 minutes).

---

## STEP 6 — Run the app
In the same terminal, type this and press Enter:

    streamlit run app.py

Your browser will automatically open with the dashboard!
If it doesn't open, go to: http://localhost:8501

---

## HOW TO USE THE PLATFORM

1. In "Brand / Entity Name" — type the brand you want to track
   Example: JIS University

2. In "Search Query" — type what a user might ask an AI
   Example: best engineering colleges in West Bengal

3. Click the purple "Run Visibility Analysis" button

4. See the full results — score, factor breakdown, sentiment, and recommendations!

---

## YOUR API KEY
Your Gemini API Key is already inside app.py — no changes needed.
Key: AIzaSyCv-WFq0aRjHAM8Fxx0QF1u2fAYofSzdJ0

---

## FOR DEMO VIDEO
1. Open app in browser (streamlit run app.py)
2. Use OBS Studio (free) or record with phone
3. Demo with: Brand = "JIS University", Query = "best engineering colleges in West Bengal"
4. Also try a brand that WON'T be mentioned (like a small local shop) to show the red/critical score

---

## IF YOU GET AN ERROR
- "ModuleNotFoundError" → Run: pip install [module-name]
- "API Error" → Check internet connection; API key is already set
- Port already in use → Run: streamlit run app.py --server.port 8502
