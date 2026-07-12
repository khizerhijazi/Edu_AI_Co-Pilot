import google.generativeai as genai

# ===============================
# Gemini API Key
# ===============================
API_KEY = ""

genai.configure(api_key=API_KEY)


def generate_ai_insight(stats):

    prompt = f"""
You are an AI Education Assistant.

Analyze the following student performance statistics.

Total Students: {stats['total']}
High Performers: {stats['high']}
Medium Performers: {stats['medium']}
Low Performers: {stats['low']}

Average Study Hours: {stats['avg_study']}
Average Attendance: {stats['avg_attendance']}
Average Sleep Hours: {stats['avg_sleep']}
Average Stress Level: {stats['avg_stress']}
Average Exam Score: {stats['avg_exam']}

Write:
1. Overall Performance
2. Problems Found
3. Suggestions for Students

Keep the answer simple and under 200 words.
"""

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:
        return f"Gemini Error: {str(e)}"