# CmdAgent v2 – תרגום שפה טבעית לפקודות CLI

Agent בפייתון שמקבל הוראות בשפה טבעית (עברית או אנגלית) וממיר אותן לפקודות טרמינל ומריץ אותן בפועל, באמצעות GPT-4o-mini עם Function Calling וממשק Gradio.

## יכולות

- קבלת קלט חופשי בעברית או אנגלית
- זיהוי אוטומטי של מערכת ההפעלה לפני יצירת הפקודה
- תרגום לפקודות CLI מדויקות דרך OpenAI API
- הרצת הפקודות בפועל על המכונה המקומית
- ממשק ווב אינטראקטיבי עם Gradio
- ארכיטקטורת Function Calling — ה-LLM מחליט מה לקרוא, הקוד מריץ

## טכנולוגיות

Python · OpenAI API · Function Calling · Gradio · python-dotenv

## מבנה הפרויקט

```
cmdAgent_v2/
├── main.py          # נקודת כניסה
├── agent.py         # לוגיקת הסוכן ולולאת Function Calling
├── tools.py         # הגדרות הכלים עבור ה-LLM
├── tool_runner.py   # מימוש הפונקציות בפועל
├── ui.py            # ממשק Gradio
├── requirements.txt
└── .env.example
```

## התקנה והפעלה

1. שכפל את הריפו
2. התקן תלויות:
   ```bash
   pip install -r requirements.txt
   ```
3. צור קובץ `.env`:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
4. הפעל:
   ```bash
   python main.py
   ```

## איך זה עובד

```
משתמש → agent.py → LLM (GPT-4o-mini)
                        ↓
                  get_os_info()        ← זיהוי OS
                        ↓
                  execute_command()    ← הרצת הפקודה
                        ↓
                   תוצאה למשתמש
```

ה-LLM מחליט בעצמו מתי לקרוא לכל כלי — הקוד רק מגדיר מה קיים ומריץ בפועל.

## דוגמאות שימוש

| קלט | פקודה שנוצרה | פלט |
|-----|-------------|-----|
| תראה את הקבצים בתיקייה | `ls -la` | רשימת קבצים |
| show running processes | `ps aux` | תהליכים פעילים |
| בדוק שימוש בדיסק | `df -h` | פירוט דיסק |
| what's my IP address | `hostname -I` | כתובת IP |
