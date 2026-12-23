"""osv_query.py - ask the OSV API about one package version."""
import json
import sys
import urllib.request

def body(name, version, ecosystem):
    return {"version": version, "package": {"name": name, "ecosystem": ecosystem}}

def query(name, version, ecosystem, opener=urllib.request.urlopen):
    request = urllib.request.Request("https://api.osv.dev/v1/query",
                                     data=json.dumps(body(name, version, ecosystem)).encode(),
                                     headers={"Content-Type": "application/json"})
    with opener(request, timeout=15) as response:
        return [v["id"] for v in json.load(response).get("vulns", [])]

if __name__ == "__main__":
    if len(sys.argv) == 4:
        print(query(*sys.argv[1:]))
    else:
        print(body("litellm", "1.82.8", "PyPI"))
