"""Local development HTTP client. Production transport must be authenticated + encrypted."""
import json
from urllib.request import Request,urlopen

def http_post(url,obj):
    body=json.dumps(obj,separators=(',',':'),sort_keys=True).encode('utf-8')
    req=Request(url,data=body,headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=3) as resp:return json.loads(resp.read())

def http_get(url):
    with urlopen(url,timeout=3) as resp:return json.loads(resp.read())
