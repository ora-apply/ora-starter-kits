"""
Shared test setup (pytest loads this file automatically).

* Starts the local demo API once for the whole test session, on a free port.
* Gives every test an HTTP client (requests) that already knows the base URL.
* Collects each test result so run_tests.py can draw the summary chart.
"""

import csv
import socket
import sys
import threading
import time
from pathlib import Path

import pytest
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from demo_api import make_server  # noqa: E402

RESULTS = []


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="session")
def base_url():
    port = free_port()
    server = make_server(port)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}"
    for _ in range(50):  # wait until the server answers
        try:
            requests.get(url + "/health", timeout=1, proxies={"http": None, "https": None})
            break
        except requests.ConnectionError:
            time.sleep(0.1)
    yield url
    server.shutdown()
    server.server_close()


@pytest.fixture()
def api(base_url):
    session = requests.Session()
    session.trust_env = False  # ignore system proxy settings for the local demo API

    def request(method, path, **kwargs):
        kwargs.setdefault("timeout", 5)
        return session.request(method, base_url + path, **kwargs)

    session.get_ = lambda path, **kw: request("GET", path, **kw)
    session.post_ = lambda path, **kw: request("POST", path, **kw)
    yield session
    session.close()


def pytest_runtest_logreport(report):
    # record the outcome of each test (the "call" phase, or setup if it failed there)
    if report.when == "call" or (report.when == "setup" and report.outcome != "passed"):
        feature = "Other"
        for marker in ("smoke", "search", "villa", "login", "booking", "external"):
            if marker in report.keywords:
                feature = marker.capitalize()
                break
        RESULTS.append({
            "test": report.nodeid,
            "feature": feature,
            "outcome": report.outcome,
            "seconds": round(report.duration, 3),
        })


def pytest_sessionfinish(session, exitstatus):
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    with open(out / "results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["test", "feature", "outcome", "seconds"])
        writer.writeheader()
        writer.writerows(RESULTS)
