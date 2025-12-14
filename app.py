from flask import Flask, jsonify, request
from model.thermal_model import *

app = Flask(__name__)

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json or {}
    Q = data.get("power", 150)
    T_amb = data.get("ambient_temp", 25)

    return jsonify({
        "R_jc": calc_r_jc(),
        "R_TIM": calc_r_tim(),
        "R_conduction": calc_r_conduction(),
        "R_convection": calc_r_convection(),
        "R_total": calc_r_total(),
        "T_junction": calc_junction_temp(Q, T_amb)
    })

if __name__ == "__main__":
    app.run(debug=True)
