from flask import Flask, request, jsonify
import swisseph as swe
import datetime

app = Flask(__name__)

@app.route('/sun')
def sun():
    dt_str = request.args.get('datetime')

    if not dt_str:
        return jsonify({"error": "datetime required"})

    dt = datetime.datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")

    jd = swe.julday(
        dt.year, dt.month, dt.day,
        dt.hour + dt.minute/60 + dt.second/3600
    )

    result = swe.calc_ut(jd, swe.SUN)

    return jsonify({"sun_degree": result[0][0]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
