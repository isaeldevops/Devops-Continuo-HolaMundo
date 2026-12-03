from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hola_mundo():
    return """
    <html>
      <head><title>DevOps Continuo - Hola Mundo</title></head>
      <body style="font-family: Arial, sans-serif; text-align: center; margin-top: 80px;">
        <h1>Hola Mundo desde DevOps Continuo (ITLA)</h1>
        <p>Aplicacion web contenerizada con Docker.</p>
      </body>
    </html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)