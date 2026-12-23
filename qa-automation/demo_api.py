"""
demo_api.py - a tiny holiday-villa booking API used ONLY as a practice target for tests.
=====================================================================================
Runs locally on your own laptop (no internet needed) using only the Python
standard library, so there is nothing extra to install for the server itself.

Start it by hand (optional - run_tests.py starts it automatically):
    python demo_api.py
Then open http://127.0.0.1:8765/health in your browser.\n\nNote: bookings are kept in memory, so restarting the server clears them.

Endpoints
---------
GET  /health                         -> {"status": "ok"}
GET  /api/villas                     -> list of villas
GET  /api/villas?city=Shiraz&guests=4&max_price=150   -> filtered list
GET  /api/villas?guests=abc          -> 400 (guests must be a number)
GET  /api/villas/<id>                -> one villa, or 404
POST /api/login   {"email","password"}            -> 200 + token, or 401 / 400
POST /api/bookings {"villa_id","check_in","check_out","guests"}  -> 201, or 400 / 404 / 409
GET  /api/bookings/<id>              -> one booking, or 404

All villa names, prices and users below are made-up sample data for practice.
"""

import json
import re
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
DEFAULT_PORT = 8765

VILLAS = [
    {"id": 1, "name": "Garden Villa Rose", "city": "Shiraz", "guests": 4, "price_per_night": 85, "rating": 4.7},
    {"id": 2, "name": "Seaside Cottage", "city": "Rasht", "guests": 2, "price_per_night": 60, "rating": 4.3},
    {"id": 3, "name": "Mountain Lodge", "city": "Hamedan", "guests": 6, "price_per_night": 120, "rating": 4.8},
    {"id": 4, "name": "City Apartment", "city": "Tehran", "guests": 3, "price_per_night": 70, "rating": 4.1},
    {"id": 5, "name": "Olive Grove House", "city": "Shiraz", "guests": 5, "price_per_night": 140, "rating": 4.9},
    {"id": 6, "name": "Forest Cabin", "city": "Rasht", "guests": 4, "price_per_night": 95, "rating": 4.5},
]

USERS = {"qa.test@example.com": "Passw0rd!"}

BOOKINGS = {}
NEXT_BOOKING_ID = 1001


def parse_date(text):
    try:
        return date.fromisoformat(str(text))
    except (TypeError, ValueError):
        return None


class Handler(BaseHTTPRequestHandler):
    server_version = "DemoVillaAPI/1.0"

    # silence the default "one log line per request" output
    def log_message(self, fmt, *args):
        pass

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length == 0:
            return None
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None

    # ----------------------------------------------------------------- GET
    def do_GET(self):
        url = urlparse(self.path)
        path = url.path.rstrip("/") or "/"
        query = parse_qs(url.query)

        if path == "/health":
            return self.send_json(200, {"status": "ok"})

        if path == "/api/villas":
            results = list(VILLAS)
            if "city" in query:
                city = query["city"][0].strip().lower()
                results = [v for v in results if v["city"].lower() == city]
            if "guests" in query:
                try:
                    guests = int(query["guests"][0])
                except ValueError:
                    return self.send_json(400, {"error": "guests must be a whole number"})
                if guests < 1:
                    return self.send_json(400, {"error": "guests must be at least 1"})
                results = [v for v in results if v["guests"] >= guests]
            if "max_price" in query:
                try:
                    max_price = float(query["max_price"][0])
                except ValueError:
                    return self.send_json(400, {"error": "max_price must be a number"})
                results = [v for v in results if v["price_per_night"] <= max_price]
            return self.send_json(200, {"count": len(results), "results": results})

        m = re.fullmatch(r"/api/villas/(\d+)", path)
        if m:
            villa = next((v for v in VILLAS if v["id"] == int(m.group(1))), None)
            if villa is None:
                return self.send_json(404, {"error": "villa not found"})
            return self.send_json(200, villa)

        m = re.fullmatch(r"/api/bookings/(\d+)", path)
        if m:
            booking = BOOKINGS.get(int(m.group(1)))
            if booking is None:
                return self.send_json(404, {"error": "booking not found"})
            return self.send_json(200, booking)

        return self.send_json(404, {"error": "endpoint not found"})

    # ---------------------------------------------------------------- POST
    def do_POST(self):
        global NEXT_BOOKING_ID
        path = urlparse(self.path).path.rstrip("/")
        data = self.read_json()

        if path == "/api/login":
            if not isinstance(data, dict) or not data.get("email") or not data.get("password"):
                return self.send_json(400, {"error": "email and password are required"})
            if USERS.get(data["email"]) != data["password"]:
                return self.send_json(401, {"error": "invalid email or password"})
            return self.send_json(200, {"token": "demo-token-123", "email": data["email"]})

        if path == "/api/bookings":
            if not isinstance(data, dict):
                return self.send_json(400, {"error": "request body must be JSON"})
            missing = [f for f in ("villa_id", "check_in", "check_out", "guests") if f not in data]
            if missing:
                return self.send_json(400, {"error": "missing fields: " + ", ".join(missing)})
            villa = next((v for v in VILLAS if v["id"] == data["villa_id"]), None)
            if villa is None:
                return self.send_json(404, {"error": "villa not found"})
            check_in, check_out = parse_date(data["check_in"]), parse_date(data["check_out"])
            if check_in is None or check_out is None:
                return self.send_json(400, {"error": "dates must use the format YYYY-MM-DD"})
            if check_out <= check_in:
                return self.send_json(400, {"error": "check_out must be after check_in"})
            if not isinstance(data["guests"], int) or data["guests"] < 1:
                return self.send_json(400, {"error": "guests must be a whole number of at least 1"})
            if data["guests"] > villa["guests"]:
                return self.send_json(400, {"error": f"villa fits at most {villa['guests']} guests"})
            for b in BOOKINGS.values():
                if b["villa_id"] == villa["id"] and check_in < parse_date(b["check_out"]) \
                        and parse_date(b["check_in"]) < check_out:
                    return self.send_json(409, {"error": "villa is already booked for these dates"})
            nights = (check_out - check_in).days
            booking = {
                "id": NEXT_BOOKING_ID,
                "villa_id": villa["id"],
                "check_in": check_in.isoformat(),
                "check_out": check_out.isoformat(),
                "guests": data["guests"],
                "nights": nights,
                "total_price": nights * villa["price_per_night"],
                "status": "confirmed",
            }
            BOOKINGS[NEXT_BOOKING_ID] = booking
            NEXT_BOOKING_ID += 1
            return self.send_json(201, booking)

        return self.send_json(404, {"error": "endpoint not found"})


def make_server(port=DEFAULT_PORT):
    return ThreadingHTTPServer((HOST, port), Handler)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    print(f"Demo villa API running at http://{HOST}:{port}  (press Ctrl+C to stop)")
    try:
        make_server(port).serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
