from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")

def home():

    maquinas = 6
    falhas = 2
    eficiencia = 85

    return render_template(
        "index.html",
        maquinas=maquinas,
        falhas=falhas,
        eficiencia=eficiencia
    )

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000, debug=True)