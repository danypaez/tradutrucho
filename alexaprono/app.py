import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("API_KEY_GEMINI")
MODEL = os.getenv("MODEL_GEMINI", "models/gemini-1.5-flash")

client = genai.Client(api_key=API_KEY)

app = Flask(__name__)


# =========================
# TRADUCCIÓN SIMPLE CHINO + PINYIN
# =========================
def traducir(texto):

    prompt = f"""
Eres un traductor de español a chino mandarín.

REGLAS:
- Traduce SOLO al chino simplificado
- Máximo 5 a 7 palabras
- Devuelve también el pinyin
- NO explicaciones
- NO texto extra

FORMATO EXACTO:

CHINO: ...
PINYIN: ...

Texto:
{texto}
"""

    config = types.GenerateContentConfig(
        temperature=0.2,
        max_output_tokens=80
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=config
    )

    return response.text.strip()


# =========================
# ROUTES
# =========================
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/traducir", methods=["POST"])
def traducir_route():
    data = request.get_json()
    texto = data.get("texto")

    resultado = traducir(texto)

    return jsonify({"resultado": resultado})


if __name__ == "__main__":
    app.run(debug=True)