import math
from flask import Flask, render_template, render_template_string, request

g0 = 9.81  # m/s^2

def tsiolkovsky(m0, mf, Isp, payload=0):
    ve = Isp * g0
    delta_v = ve * math.log((m0 + payload) / mf)
    return delta_v

app = Flask(__name__)

RAZZI = [
    {"name": "Falcon 9", "m0": 2970000, "mf": 130000, "isp": 263, "img": "falcon9.jpeg"},
    {"name": "Space Shuttle", "m0": 2970000, "mf": 120000, "isp": 263, "img": "spaceshuttle.jpeg"},
    {"name": "Vostok", "m0": 7330000, "mf": 286000, "isp": 316, "img": "Vostok.jpeg"}
]


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    selected = None
    if request.method == "POST":
        if "select" in request.form:
            selected = int(request.form["select"])
        elif "rocket" in request.form:
            try:
                selected = int(request.form["rocket"])
                m0 = float(request.form["m0"])
                mf = float(request.form["mf"])
                isp = float(request.form["isp"])
                payload = float(request.form.get("payload", 0))
                delta_v = tsiolkovsky(m0, mf, isp, payload)
                result = f"{delta_v/1000:.2f}"
            except Exception:
                result = "Errore nei dati inseriti."
    return render_template("index.html", result=result, rockets=RAZZI, selected=selected)

if __name__ == "__main__":
    app.run(debug=True)