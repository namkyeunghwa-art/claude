# 네이버 검색광고 API 클라이언트 (키는 accounts.json 에서만 읽고, 화면에 출력하지 않음)
import base64
import hashlib
import hmac
import json
import time
from pathlib import Path

import requests

BASE = "https://api.searchad.naver.com"
HERE = Path(__file__).resolve().parent
ACCOUNTS_FILE = HERE / "accounts.json"


class ApiError(Exception):
    def __init__(self, status, text, uri):
        super().__init__(f"HTTP {status} {uri}: {text}")
        self.status = status
        self.text = text
        self.uri = uri


class NaverAPI:
    def __init__(self, name, customer_id, api_key, secret_key):
        self.name = name
        self.customer_id = str(customer_id).strip()
        self._api_key = str(api_key).strip()
        self._secret = str(secret_key).strip()
        self.s = requests.Session()

    def __repr__(self):  # 키 노출 방지
        return f"<NaverAPI {self.name}>"

    def _headers(self, method, uri):
        ts = str(int(time.time() * 1000))
        msg = f"{ts}.{method}.{uri}".encode()
        sig = base64.b64encode(hmac.new(self._secret.encode(), msg, hashlib.sha256).digest()).decode()
        return {
            "X-Timestamp": ts,
            "X-API-KEY": self._api_key,
            "X-Customer": self.customer_id,
            "X-Signature": sig,
            "Content-Type": "application/json; charset=UTF-8",
        }

    def req(self, method, uri, params=None, body=None, retries=4):
        last = None
        for i in range(retries):
            r = self.s.request(method, BASE + uri, params=params, json=body,
                               headers=self._headers(method, uri), timeout=30)
            if r.status_code == 429 or r.status_code >= 500:
                last = r
                time.sleep(1 + i * 2)
                continue
            if r.status_code >= 400:
                raise ApiError(r.status_code, r.text[:500], uri)
            return r.json() if r.text else None
        raise ApiError(last.status_code, last.text[:500], uri)

    # --- 조회 ---
    def bizmoney(self):
        return self.req("GET", "/billing/bizmoney")

    def campaigns(self):
        return self.req("GET", "/ncc/campaigns") or []

    def adgroups(self, campaign_id=None):
        return self.req("GET", "/ncc/adgroups",
                        params={"nccCampaignId": campaign_id} if campaign_id else None) or []

    def keywords(self, adgroup_id):
        return self.req("GET", "/ncc/keywords", params={"nccAdgroupId": adgroup_id}) or []

    def stats(self, ids, fields, since, until, breakdown=None):
        """ids 최대 50개씩 나눠 호출. 응답 data 리스트를 합쳐 반환."""
        out = []
        ids = list(ids)
        for i in range(0, len(ids), 50):
            params = {
                "ids": ",".join(ids[i:i + 50]),
                "fields": json.dumps(fields),
                "timeRange": json.dumps({"since": since, "until": until}),
            }
            if breakdown:
                params["breakdown"] = breakdown
            res = self.req("GET", "/stats", params=params) or {}
            out.extend(res.get("data", []) if isinstance(res, dict) else res)
        return out

    # --- 변경 ---
    def set_keyword_bid(self, kw, bid):
        body = {
            "nccKeywordId": kw["nccKeywordId"],
            "nccAdgroupId": kw["nccAdgroupId"],
            "bidAmt": int(bid),
            "useGroupBidAmt": False,
        }
        return self.req("PUT", f"/ncc/keywords/{kw['nccKeywordId']}",
                        params={"fields": "bidAmt"}, body=body)


def load_accounts():
    if not ACCOUNTS_FILE.exists():
        raise SystemExit(f"accounts.json 이 없습니다: {ACCOUNTS_FILE}\n"
                         "accounts.example.json 을 복사해서 accounts.json 으로 만들고 키를 넣어 주세요.")
    return json.loads(ACCOUNTS_FILE.read_text(encoding="utf-8-sig"))


def get_api(name):
    accts = load_accounts()
    if name not in accts:
        raise SystemExit(f"accounts.json 에 '{name}' 계정이 없습니다. 있는 계정: {', '.join(accts)}")
    a = accts[name]
    for k in ("customer_id", "api_key", "secret_key"):
        if not str(a.get(k, "")).strip():
            raise SystemExit(f"accounts.json '{name}' 의 {k} 가 비어 있습니다.")
    return NaverAPI(name, a["customer_id"], a["api_key"], a["secret_key"])
