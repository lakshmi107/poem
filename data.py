from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = genai.Client(api_key=os.getenv("api"))

@app.route("/", methods=["GET", "POST"])
def index():
    poem = ""   # ✅ always define the variable

    if request.method == "POST":
        topic = request.form["topic"]

        prompt = f"""
        Write a short, creative poem about {topic}.
        The poem should have multiple lines and expressive language.
        """

        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )

        poem = response.text.strip()

    return render_template("index.html", poem=poem)

if __name__ == "__main__":
    app.run(debug=True)