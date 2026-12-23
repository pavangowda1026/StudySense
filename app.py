import json
import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from pypdf import PdfReader

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_text_from_pdf(file_stream):
  """Extract text safely from an uploaded PDF file."""
  reader = PdfReader(file_stream)
  pages_text = []
  for page in reader.pages:
    text = page.extract_text()
    if text:
      pages_text.append(text.strip())
  return "\n\n".join(pages_text)


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/api/generate", methods=["POST"])
def generate_study_kit():
  try:
    raw_text = ""

    # Accept either a PDF file upload or pasted notes
    if "pdf" in request.files and request.files["pdf"].filename != "":
      pdf_file = request.files["pdf"]
      if not pdf_file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Please upload a valid .pdf file."}), 400
      raw_text = extract_text_from_pdf(pdf_file.stream)
    else:
      raw_text = request.form.get("notes", "").strip()

    if not raw_text or len(raw_text) < 20:
      return (
          jsonify({
              "error": (
                  "Please upload a readable PDF or paste at least a few"
                  " sentences of notes."
              )
          }),
          400,
      )

    # Limit input length so responses stay fast and within limits
    trimmed_text = raw_text[:12000]

    prompt = f"""
You are StudySense, an exam revision assistant for engineering students.
Analyze the following lecture notes and return ONLY valid JSON with no markdown code fences.

Required JSON format:
{{
  "summary": [
    "Key point 1 in simple, easy-to-remember language",
    "Key point 2",
    "Key point 3",
    "Key point 4",
    "Key point 5"
  ],
  "mcqs": [
    {{
      "question": "Question text here?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer_index": 0,
      "explanation": "Brief explanation of why this option is correct."
    }}
  ]
}}

Generate exactly 5 concise bullet points for "summary" and exactly 5 questions for "mcqs".

Notes:
{trimmed_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    # Clean accidental markdown fences if the model adds them
    cleaned = response.text.strip()
    if cleaned.startswith("```"):
      cleaned = cleaned.replace("```json", "").replace("```", "").strip()

    data = json.loads(cleaned)
    return jsonify(data)

  except json.JSONDecodeError:
    return (
        jsonify(
            {"error": "AI returned an unexpected format. Please try again."}
        ),
        500,
    )
  except Exception as e:
    return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
  app.run(debug=True)