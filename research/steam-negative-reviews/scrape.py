# usage: scrape.py OUT.json negativereviews|positivereviews FILTER LANG(english|all) MAXPAGES
import sys, re, json, html, time, urllib.request, urllib.parse
out, kind, filt, lang, maxp = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
UA = {'User-Agent': 'Mozilla/5.0'}
def fetch(url):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode('utf-8','replace')
        except Exception as e: print('retry', e, flush=True); time.sleep(3*(i+1))
    raise SystemExit('fetch failed')
fl = 'default' if lang == 'english' else 'all'
url = f'https://steamcommunity.com/app/434520/{kind}/?browsefilter={filt}&l=english&filterLanguage={fl}'
seen, reviews = set(), []
for p in range(maxp):
    h = fetch(url)
    for c in h.split('class="apphub_Card ')[1:]:
        u = re.search(r'data-modal-content-url="([^"]+)"', c)
        if not u or '/recommended/' not in u.group(1) or u.group(1) in seen: continue
        seen.add(u.group(1))
        m = re.search(r'<div class="apphub_CardTextContent">(.*?)</div>\s*</div>', c, re.S)
        if not m: continue
        body = m.group(1)
        date = re.search(r'<div class="date_posted">(.*?)</div>', body, re.S)
        body = re.sub(r'<div class="(date_posted|early_access_review|received_compensation)">.*?</div>', '', body, flags=re.S)
        text = html.unescape(re.sub(r'<br\s*/?>', '\n', body)); text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'^\s*Product received for free\s*', '', text).strip()
        hrs = re.search(r'<div class="hours">(.*?)</div>', c, re.S)
        hel = re.search(r'<div class="found_helpful">(.*?)</div>', c, re.S)
        hel = re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',hel.group(1))).strip() if hel else ''
        n = re.search(r'([\d,]+) (?:people|person) found this review helpful', hel)
        reviews.append({'url': u.group(1), 'hours': hrs.group(1).strip() if hrs else '',
            'date': date.group(1).strip() if date else '', 'helpful': int(n.group(1).replace(',','')) if n else 0,
            'text': text})
    form = re.search(r'<form[^>]*id="MoreContentForm\d+"[^>]*action="([^"]+)"[^>]*>(.*?)</form>', h, re.S)
    print(p+1, len(reviews), flush=True)
    if not form: break
    params = re.findall(r'<input type="hidden" name="([^"]*)" value="([^"]*)"', form.group(2))
    url = form.group(1) + '?' + urllib.parse.urlencode(params)
    time.sleep(1.2)
json.dump(reviews, open(out, 'w'), indent=1, ensure_ascii=False)
