# -*- coding: utf-8 -*-
"""
אפליקציית Gradio לתרגום הוראות בשפה טבעית לפקודות CLI
מפתחת: [השם שלך]
תאריך: נובמבר 2024

מטרת האפליקציה:
- קבלת הוראות בעברית או אנגלית מהמשתמש
- תרגום ההוראות לפקודות טרמינל מדויקות
- הצגת התוצאות בממשק ידידותי למשתמש
"""

# ייבוא הספריות הנדרשות
import gradio as gr  # ספרייה ליצירת ממשק משתמש אינטראקטיבי
import os  # ספרייה לעבודה עם משתנים של מערכת ההפעלה
from dotenv import load_dotenv  # ספרייה לטעינת משתני סביבה מקובץ .env
import google.generativeai as genai  # ספרייה לעבודה עם Gemini API של Google

# טעינת משתני הסביבה מקובץ .env (אם קיים)
load_dotenv()



def translate_to_cli(instruction: str) -> str:
    """
    פונקציה מרכזית לתרגום הוראות בשפה טבעית לפקודות CLI
    עם אינטגרציה אמיתית ל-OpenAI API
    """
    
    # נקה את הקלט מרווחים מיותרים
    instruction = instruction.strip()
    
    # בדיקה אם הקלט ריק
    if not instruction:
        return "❌ אנא הזן הוראה תקינה"
    
    # בדיקת קיום מפתח API
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        return "❌ שגיאה: לא נמצא מפתח Gemini API תקין.\n" \
               "אנא הגדר את GEMINI_API_KEY בקובץ .env"
    
    try:
        # הגדרת הלקוח של Gemini
        genai.configure(api_key=api_key)
        
        # הכנת הפרומפט למודל
        system_prompt = """אתה מומחה בפקודות CLI ומערכות הפעלה.
        המשימה שלך היא לתרגם הוראות בשפה טבעית (עברית או אנגלית) לפקודות טרמינל מדויקות.
        
        חוקים חשובים:
        1. החזר רק את הפקודה, ללא הסברים נוספים
        2. אם ההוראה לא ברורה, הצע פקודה כללית
        3. התמקד בפקודות Linux/Unix נפוצות
        4. אל תוסיף טקסט מיותר
        
        דוגמאות:
        - "תראי קבצים" → ls -la
        - "show processes" → ps aux
        - "check disk space" → df -h"""
        
        # קריאה למודל Gemini (מודל כללי נתמך)
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(
            [
                system_prompt,
                f"הוראת משתמש: {instruction}"
            ]
        )

        # חילוץ התשובה
        cli_command = response.text.strip()
        
        # ניקוי התשובה מתווים מיותרים
        cli_command = cli_command.replace('`', '').replace('"', '').replace("'", '')
        
        return f"💻 {cli_command}"
        
    except Exception as e:
        return f"❌ שגיאה כללית: {str(e)}"


def create_interface():
    """
    יצירת ממשק המשתמש של Gradio
    
    הפונקציה בונה את כל רכיבי הממשק:
    - כותרת ותיאור
    - שדות קלט ופלט
    - כפתורים
    - עיצוב CSS
    """
    
    # עיצוב CSS מותאם אישית לממשק
    custom_css = """
    /* עיצוב כללי לממשק */
    .gradio-container {
        max-width: 800px !important;
        margin: 0 auto !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* עיצוב הכותרת הראשית */
    .main-header {
        text-align: center;
        color: #2c3e50;
        margin-bottom: 20px;
        font-size: 2.2em;
        font-weight: bold;
    }
    
    /* עיצוב התיאור */
    .description {
        text-align: center;
        color: #7f8c8d;
        margin-bottom: 30px;
        font-size: 1.1em;
        line-height: 1.6;
    }
    
    /* עיצוב שדה הקלט - תמיכה ב-RTL לעברית */
    .input-text textarea {
        border-radius: 10px !important;
        border: 2px solid #e0e6ed !important;
        padding: 15px !important;
        font-size: 16px !important;
        direction: rtl !important; /* תמיכה בעברית */
        text-align: right !important;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1) !important;
        transition: all 0.3s ease !important;
    }
    
    .input-text textarea:focus {
        border-color: #3498db !important;
        box-shadow: 0 4px 15px rgba(52, 152, 219, 0.2) !important;
    }
    
    /* עיצוב שדה הפלט */
    .output-text textarea {
        border-radius: 10px !important;
        border: 2px solid #e8f5e8 !important;
        padding: 15px !important;
        font-size: 16px !important;
        background-color: #f8fff8 !important;
        font-family: 'Courier New', monospace !important;
        direction: ltr !important; /* פקודות CLI תמיד LTR */
        text-align: left !important;
    }
    
    /* עיצוב הכפתור */
    .submit-btn {
        background: linear-gradient(135deg, #3498db, #2980b9) !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 12px 30px !important;
        color: white !important;
        font-size: 16px !important;
        font-weight: bold !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(52, 152, 219, 0.3) !important;
    }
    
    .submit-btn:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(52, 152, 219, 0.4) !important;
    }
    
    /* עיצוב ה-Footer */
    .footer {
        text-align: center;
        margin-top: 30px;
        padding: 20px;
        background-color: #f8f9fa;
        border-radius: 10px;
        color: #6c757d;
        font-size: 14px;
    }
    """
    
    # יצירת הממשק עם Gradio
    with gr.Blocks(css=custom_css, title="Natural Command → CLI") as app:
        
        # כותרת ראשית
        gr.HTML("""
        <div class="main-header">
            🤖 Natural Command → Terminal CLI
        </div>
        """)
        
        # תיאור האפליקציה
        gr.HTML("""
        <div class="description">
            💬 הזן הוראה בעברית או אנגלית וקבל פקודת טרמינל מתאימה<br>
            🎯 דוגמאות: "תראי את הקבצים" | "show running processes"
        </div>
        """)
        
        # יצירת שורה עם שני עמודים
        with gr.Row():
            with gr.Column(scale=1):
                # שדה קלט להוראה
                instruction_input = gr.Textbox(
                    label="🗣️ הוראה בשפה טבעית",
                    placeholder="לדוגמה: תראי את הקבצים בתיקייה הנוכחית...",
                    lines=3,
                    elem_classes=["input-text"]
                )
                
                # כפתור התרגום
                translate_btn = gr.Button(
                    "💻 תרגום לפקודת CLI",
                    elem_classes=["submit-btn"],
                    variant="primary"
                )
            
            with gr.Column(scale=1):
                # שדה פלט לפקודת CLI
                cli_output = gr.Textbox(
                    label="⚡ פקודת CLI",
                    placeholder="כאן תופיע פקודת הטרמינל...",
                    lines=3,
                    interactive=False,  # קריאה בלבד
                    elem_classes=["output-text"]
                )
        
        # חיבור הכפתור לפונקציה
        translate_btn.click(
            fn=translate_to_cli,  # הפונקציה שתופעל
            inputs=instruction_input,  # הקלט
            outputs=cli_output  # הפלט
        )
        
        # אפשרות לשליחה עם Enter
        instruction_input.submit(
            fn=translate_to_cli,
            inputs=instruction_input,
            outputs=cli_output
        )
        
        # Footer עם דוגמאות שימוש
        gr.HTML("""
        <div class="footer">
            <strong>💡 דוגמאות לשימוש:</strong><br>
            🔹 "תראי את הקבצים בתיקייה" → <code>ls -la</code><br>
            🔹 "show running processes" → <code>ps aux</code><br>
            🔹 "בדוק את השימוש בדיסק" → <code>df -h</code><br><br>
            
            <em>⚠️ שים לב: זהו שלד ראשוני. בשלב הבא יתווסף חיבור אמיתי ל-OpenAI API</em>
        </div>
        """)
    
    return app


def main():
    """
    פונקציה ראשית להפעלת האפליקציה
    
    כאן מתבצעת יצירת הממשק והפעלתו.
    בשלב הבא ניתן להוסיף כאן בדיקות נוספות כמו:
    - בדיקת קיום מפתח API
    - הגדרות נוספות
    - לוגים
    """
    
    print("🚀 מתחיל להפעיל את אפליקציית תרגום הוראות ל-CLI...")
    
    # בדיקת מפתח API
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("⚠️  אזהרה: לא נמצא מפתח Gemini API תקין")
        print("📝 אנא הגדר את המפתח GEMINI_API_KEY בקובץ .env")
        print("🔗 קבל מפתח מ: https://aistudio.google.com/app/apikey")
    else:
        print("✅ מפתח Gemini API נמצא - האפליקציה מוכנה לשימוש!")
    
    # יצירת הממשק
    app = create_interface()
    
    # הפעלת השרת
    # share=True יאפשר גישה מחוץ למחשב המקומי (אופציונלי)
    app.launch(
        server_name="127.0.0.1",  # כתובת מקומית בלבד
        server_port=7860,  # פורט ברירת מחדל של Gradio
        share=False,  # ללא שיתוף חיצוני
        debug=True  # מצב debug לפיתוח
    )


# נקודת הכניסה לתוכנית
if __name__ == "__main__":
    main()
