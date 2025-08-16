from myweb import app
from flask import request, render_template, jsonify
import serial.tools.list_ports


@app.route("/")
def route():
    return render_template("datapage.html")


@app.route("/reqdatapage")
def reqdata():
    ports = serial.tools.list_ports.comports()

    serialinstance = serial.Serial()

    useport = "COM5"

    serialinstance.baudrate = 9600
    serialinstance.port = useport
    serialinstance.open()

    # testing with dummy data
    data = {"aqi": "50", "humd": "40", "temp": "30"}

    data = {}

    while True:
        for i in range(0, 3):
            if serialinstance.in_waiting:
                packet = serialinstance.readline()
                hasil = packet.decode("utf")
                if "aqi" in hasil:
                    data["Air Quality Index"] = hasil.replace("aqi\r\n", "")
                if "humd" in hasil:
                    data["Humidity(%)"] = hasil.replace("humd\r\n", "")
                if "temp" in hasil:
                    data["Temperature(C)"] = hasil.replace("temp\r\n", "")
        if len(data) == 3:
            final_data = data
            break
    if request.args.get("format") == "json":
        return jsonify(data)
    else:
        # using render template for web version
        return render_template('apidatapage.html', final_data=data)
