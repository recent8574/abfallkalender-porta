from flask import Flask, render_template, request, send_file, jsonify
import requests, json, io, time
from datetime import datetime, date, timezone, timedelta
from icalendar import Calendar, Event

app = Flask(__name__)

API_URL = ("https://formcycle.owl-it.de/frontend-server/datenquellejson"
           "?mandantName=Stadt-Porta-Westfalica"
           "&name=Appointment2027_PDFERstellung_kompakt")

SECTION_NAMES = {
    "90": "Restmüll",
    "91": "Sperrmüll / Schadstoffmobil",
    "92": "Papier",
    "98": "Gelbe Tonne",
    "96": "Bio",
    "97": "Saison-Bio",
    "99": "Windelsack",
}

CET = timezone(timedelta(hours=1))
_cache = {"data": None, "ts": 0}

def load_data():
    if _cache["data"] and time.time() - _cache["ts"] < 3600:
        return _cache["data"]
    r = requests.get(API_URL, headers={"User-Agent": "Abfallkalender/1.0"}, timeout=30)
    r.raise_for_status()
    _cache["data"] = r.json()
    _cache["ts"] = time.time()
    return _cache["data"]

def ts_to_date(ts_ms: int) -> date:
    return datetime.fromtimestamp(ts_ms / 1000, tz=CET).date()

def get_termine(location_id: str) -> list:
    data = load_data()
    return [row for row in data["data"] if row[0] == location_id]

def generate_ics(termine: list, strassen_name: str, jahr: int = 2027) -> bytes:
    cal = Calendar()
    cal.add('prodid', f'-//Porta Westfalica//Abfallkalender {jahr}//DE')
    cal.add('version', '2.0')
    cal.add('calscale', 'GREGORIAN')
    cal.add('x-wr-calname', f'Abfallkalender {strassen_name} {jahr}')

    for row in termine:
        loc_id, section_id, ts_ms = row[0], row[1], row[2]
        d = ts_to_date(ts_ms)
        fraktion = SECTION_NAMES.get(section_id, f"Abfallart {section_id}")

        ev = Event()
        ev.add('uid', f'abfall-{d.isoformat()}-{strassen_name}-{fraktion}@pw')
        ev.add('dtstamp', datetime.utcnow())
        ev.add('dtstart', d)
        ev.add('summary', f'Abfuhr: {fraktion}')
        ev.add('description', f'Straße: {strassen_name}\nAbfallart: {fraktion}')
        ev.add('transp', 'TRANSPARENT')
        cal.add_component(ev)

    return cal.to_ical()   


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/termine')
def api_termine():
    lid = request.args.get('locationId', '')
    termine = get_termine(lid)
    result = []
    for row in termine:
        d = ts_to_date(row[2])
        fraktion = SECTION_NAMES.get(row[1], f"Abfallart {row[1]}")
        result.append({"datum": d.isoformat(), "fraktion": fraktion})
    result.sort(key=lambda x: x["datum"])
    return jsonify(result)

@app.route('/export/ics')
def export_ics():
    lid = request.args.get('locationId', '')
    name = request.args.get('strasse', 'Unbekannt')
    if not lid:
        return "Keine Straße gewählt", 400
    termine = get_termine(lid)
    ics = generate_ics(termine, name)
    safe = (name.replace(" ", "_").replace("/", "_")
                .replace("ä","ae").replace("ö","oe")
                .replace("ü","ue").replace("ß","ss"))
    return send_file(io.BytesIO(ics), mimetype='text/calendar',
                     as_attachment=True, download_name=f'abfall_{safe}_2027.ics')

if __name__ == '__main__':
    app.run(debug=True, port=5000)   
