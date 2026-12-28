import json
import sys
import urllib.request
import urllib.error

url = "http://127.0.0.1:8000"


def request(path, data=None):
    body = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(url + path, data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as response:
        return response.status, json.load(response)


if __name__ == "__main__":
    status, health = request("/health")
    assert status == 200 and health["status"] == "ok"
    print("GET /health:", health)
    if "--read-only" not in sys.argv:
        status, note = request("/notes", {"title": "NURE lab 1"})
        assert status == 201 and note["title"] == "NURE lab 1"
        print("POST /notes:", note)
    status, notes = request("/notes")
    assert status == 200
    print("GET /notes:", notes)
    if "--read-only" not in sys.argv:
        assert note in notes
    else:
        assert any(n["title"] == "NURE lab 1" for n in notes), "Saved note missing"
    print("PASS")
