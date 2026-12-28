import time, hmac, hashlib, base64, json, urllib.request, urllib.parse, os
BASE="https://api.searchad.naver.com"
class API:
    def __init__(s, keyfile):
        k=json.load(open(keyfile)); s.cid=k["customer_id"]; s.key=k["api_key"]; s.sec=k["secret"]
    def req(s, method, uri, params=None, body=None):
        ts=str(int(time.time()*1000))
        sig=base64.b64encode(hmac.new(s.sec.encode(), f"{ts}.{method}.{uri}".encode(), hashlib.sha256).digest()).decode()
        url=BASE+uri+("?"+urllib.parse.urlencode(params, doseq=True) if params else "")
        data=json.dumps(body).encode() if body is not None else None
        r=urllib.request.Request(url, data=data, method=method, headers={"X-Timestamp":ts,"X-API-KEY":s.key,"X-Customer":s.cid,"X-Signature":sig,"Content-Type":"application/json; charset=UTF-8"})
        return json.loads(urllib.request.urlopen(r, timeout=30).read() or "null")
