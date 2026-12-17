import os
from flask import Flask, jsonify
from google import genai

app = Flask(__name__)

client = genai.Client()

@app.route("/")
def home():
    return "Sèvè Automatisation Gemini an aktif! Ale sou /run pou lanse l."

@app.route("/run", methods=["GET", "POST"])
def run_automation():
    try:
        prompt = "Analize tandans jodi a epi ban m 3 ide rapid nan 5 liy."

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        rezilta = response.text
        print("Rezilta Gemini:", rezilta)

        return jsonify({
            "status": "siksè",
            "rezilta": rezilta
        }), 200

    except Exception as e:
        return jsonify({
            "status": "erè",
            "mesaj": str(e)
        }), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
