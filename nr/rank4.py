# 디노블·르매리 파워링크 순위 (광고 더보기 페이지 기준 전체 순위)
# 출력: 디노블PC(3)|디노블MO(3)|르매리PC(3)|르매리MO(3), 없으면 '미노출'
import re, json, html, time, urllib.parse, urllib.request
from urllib.parse import urlparse

KWS = ["결정사", "결혼정보회사", "결혼정보업체"]
BRANDS = {"디노블": "dnoble.co.kr", "르매리": "lemarry.co.kr"}
PC_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
MO_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
URLS = {
    "PC": ("https://ad.search.naver.com/search.naver?where=ad&query={q}&pagingIndex={p}", PC_UA),
    "MO": ("https://m.ad.search.naver.com/search.naver?where=m_expd&query={q}&pagingIndex={p}", MO_UA),
}

def fetch(url, ua):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Language": "ko-KR,ko;q=0.9"})
            return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
        except Exception:
            if i == 2: raise
            time.sleep(2)

def ads(html_text):
    out = {}
    for m in re.finditer(r"data-nlog-params='(\{[^']*\})'", html_text):
        try: d = json.loads(html.unescape(m.group(1)))
        except Exception: continue
        if "ad_id" in d and "cr_rank_legacy" in d:
            out.setdefault(d["ad_id"], (int(d["cr_rank_legacy"]), d.get("display_url", "")))
    return list(out.values())

def host(u):
    h = urlparse(u if "//" in u else "http://" + u).netloc.lower()
    return h

def ranks(dev, kw):
    tmpl, ua = URLS[dev]
    found = {b: None for b in BRANDS}
    seen = set()
    for p in range(1, 4):
        lst = ads(fetch(tmpl.format(q=urllib.parse.quote(kw), p=p), ua))
        new = [a for a in lst if a not in seen]
        if not new: break
        seen.update(new)
        for r, u in new:
            h = host(u)
            for b, dom in BRANDS.items():
                if (h == dom or h.endswith("." + dom)) and (found[b] is None or r < found[b]):
                    found[b] = r
        if all(found.values()) or len(lst) < 10: break
        time.sleep(1)
    return found

res = {}
for dev in ("PC", "MO"):
    for kw in KWS:
        res[(dev, kw)] = ranks(dev, kw)
        time.sleep(1)
vals = []
for b in ("디노블", "르매리"):
    for dev in ("PC", "MO"):
        for kw in KWS:
            r = res[(dev, kw)][b]
            vals.append(str(r) if r else "미노출")
print("|".join(vals))
