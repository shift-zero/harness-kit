#!/usr/bin/env python3
"""Create a GitHub repo using API with credentials from env."""
import urllib.request, json, base64, os, sys

user = os.environ.get("GH_USER", "shift-zero")
pwd = os.environ.get("GH_PASS", "")

url = "https://api.github.com/user/repos"
data = json.dumps({
    "name": "harness-kit",
    "description": "Distilled reference, scaffold generator, and checklists for the 12 theses of harness engineering",
    "private": False
}).encode()

creds = base64.b64encode(f"{user}:{pwd}".encode()).decode()
req = urllib.request.Request(url, data=data, method="POST")
req.add_header("Authorization", f"Basic {creds}")
req.add_header("Content-Type", "application/json")
req.add_header("Accept", "application/vnd.github.v3+json")

try:
    resp = urllib.request.urlopen(req)
    result = json.loads(resp.read())
    print(f"SUCCESS: {result['html_url']}")
except urllib.error.HTTPError as e:
    body = e.read().decode()
    print(f"FAILED: {e.code} - {body[:200]}")
