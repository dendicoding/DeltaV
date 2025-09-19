import math
from flask import Flask, render_template_string, request

g0 = 9.81  # m/s^2

def tsiolkovsky(m0, mf, Isp):
    ve = Isp * g0
    delta_v = ve * math.log(m0 / mf)
    return delta_v

app = Flask(__name__)

RAZZI = [
    {"name": "Falcon 9", "m0": 2970000, "mf": 130000, "isp": 263, "img": "falcon9.jpeg"},
    {"name": "Space Shuttle", "m0": 2970000, "mf": 120000, "isp": 263, "img": "spaceshuttle.jpeg"},
    {"name": "Vostok", "m0": 7330000, "mf": 286000, "isp": 316, "img": "Vostok.jpeg"}
]


HTML = """
<!doctype html>
<title>Calcolatore Delta-V</title>
<style>
  body {
    font-family: Arial, sans-serif;
    background: #f4f4f4;
    margin: 0;
    padding: 0;
  }
  .container {
    background: #fff;
    max-width: 500px;
    margin: 40px auto;
    padding: 30px 40px 20px 40px;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  }
  h2 {
    text-align: center;
    color: #333;
  }
  .rockets {
    display: flex;
    justify-content: space-around;
    margin-bottom: 20px;
    gap: 10px;
  }
  .rocket-btn {
    border: none;
    background: none;
    cursor: pointer;
    text-align: center;
  }
  .rocket-btn img {
    width: 90px;
    height: 120px;
    object-fit: contain;
    display: block;
    margin: 0 auto 5px auto;
    transition: transform 0.2s;
  }
  .rocket-btn:hover img {
    transform: scale(1.08);
  }
  .rocket-btn span {
    display: block;
    font-size: 1em;
    color: #333;
  }
  h3 {
    text-align: center;
    color: #007bff;
    margin-top: 20px;
  }
</style>
<div class="container">
  <h2>Calcola il Delta-V scegliendo un razzo</h2>
  <form method="post">
    <div class="rockets">
      {% for rocket in rockets %}
        <button class="rocket-btn" type="submit" name="rocket" value="{{ loop.index0 }}">
          <img src="{{ url_for('static', filename=rocket.img) }}" alt="{{ rocket.name }}">
          <span>{{ rocket.name }}</span>
        </button>
      {% endfor %}
    </div>
  </form>
  {% if result is not none %}
    <h3>Δv = {{ result }} km/s</h3>
  {% endif %}
</div>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            rocket_idx = int(request.form["rocket"])
            rocket = RAZZI[rocket_idx]
            delta_v = tsiolkovsky(rocket["m0"], rocket["mf"], rocket["isp"])
            result = f"{delta_v/1000:.2f}"
            print(f"Dati razzo: m0={rocket['m0']}, mf={rocket['mf']}, Isp={rocket['isp']}")
        except Exception:
            result = "Errore nei dati inseriti."
    return render_template_string(HTML, result=result, rockets=RAZZI)

if __name__ == "__main__":
    app.run(debug=True)
