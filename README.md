# CmdAgent – תרגום שפה טבעית לפקודות CLI

Agent בפייתון שמקבל הוראות בשפה טבעית (עברית או אנגלית) וממיר אותן לפקודות טרמינל, באמצעות Gemini LLM עם Prompt Engineering וממשק Gradio.

## יכולות

- קבלת קלט חופשי בעברית או אנגלית
- תרגום לפקודות CLI מדויקות דרך Gemini API
- ממשק ווב אינטראקטיבי עם Gradio
- אינטגרציה בין מודל שפה לאפליקציה עם Prompt Engineering

## טכנולוגיות

Python · Gemini API · Gradio · Prompt Engineering · python-dotenv

## התקנה והפעלה

1. שכפל את הריפו
2. התקן תלויות:
   ```bash
   pip install -r requirements.txt
   ```
3. צור קובץ `.env`:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
4. הפעל:
   ```bash
   python app.py
   ```

## דוגמאות שימוש

| קלט | פלט |
|-----|-----|
| תראי את הקבצים | `ls -la` |
| show running processes | `ps aux` |
| בדוק שימוש בדיסק | `df -h` |