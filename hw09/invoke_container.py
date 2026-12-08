import json
from urllib import request

URL = "http://localhost:9000/2015-03-31/functions/function/invocations"
payload = {
    "image_url": "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"
}

req = request.Request(
    URL,
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with request.urlopen(req, timeout=120) as resp:
    response = json.loads(resp.read())

print("Response:", response)

body = json.loads(response["body"])
print("Q6:", round(body["straight_probability"], 3))