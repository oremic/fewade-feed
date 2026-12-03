#!/usr/bin/env python3
"""Guida TV leggera per le app fewade (TV Samsung, Fire TV): prende la guida XMLTV pubblica italiana
e tiene solo i canali di tizen/canali-italia.m3u e le prossime 36 ore.
Scrive tizen/epg.json: {"aggiornata": secondi, "canali": {"Rai 1": [[inizio, fine, titolo, descrizione], ...]}}
Lo esegue ogni giorno l'azione GitHub .github/workflows/epg.yml."""
import gzip, json, re, time, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime

FONTE = "https://epgshare01.online/epgshare01/epg_ripper_IT1.xml.gz"
ORE = 36

def norm(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\bhd\b", "", (s or "").lower()))

def secondi(t):  # "20261203071500 +0100"
    return int(datetime.strptime(t.strip(), "%Y%m%d%H%M%S %z").timestamp())

nomi = [l.rsplit(",", 1)[1].strip() for l in open("tizen/canali-italia.m3u", encoding="utf-8") if l.startswith("#EXTINF")]
req = urllib.request.Request(FONTE, headers={"User-Agent": "fewade-epg"})
radice = ET.fromstring(gzip.decompress(urllib.request.urlopen(req, timeout=120).read()))

# id XMLTV -> nomi dei canali nella nostra lista (confronto per nome semplificato, più alcuni nomi diversi)
ALIAS = {"20": ["20 Mediaset"], "tgcom": ["TGCOM 24"], "rtl1025": ["RTL 102.5", "RTL 102.5 TV"]}
cerca = {}
for n in nomi:
    cerca.setdefault(norm(n), []).append(n)
for k, v in ALIAS.items():
    cerca.setdefault(k, []).extend(x for x in v if x in nomi and x not in cerca.get(k, []))
ids = {}
for c in radice.iter("channel"):
    for k in [d.text for d in c.findall("display-name")] + [c.get("id").rsplit(".", 1)[0].replace(".", " ")]:
        if norm(k) in cerca and c.get("id") not in ids:
            ids[c.get("id")] = cerca[norm(k)]

ora, fino = time.time(), time.time() + ORE * 3600
canali = {}
for p in radice.iter("programme"):
    a, b = secondi(p.get("start")), secondi(p.get("stop"))
    if b < ora or a > fino:
        continue
    desc = (p.findtext("desc") or "").strip()
    for nome in ids.get(p.get("channel"), []):
        canali.setdefault(nome, []).append([a, b, (p.findtext("title") or "").strip(), desc[:220]])
for v in canali.values():
    v.sort()

json.dump({"aggiornata": int(ora), "canali": canali}, open("tizen/epg.json", "w", encoding="utf-8"),
          ensure_ascii=False, separators=(",", ":"))
print(len(canali), "canali su", len(nomi), "- mancano:", sorted(set(nomi) - set(canali)))
