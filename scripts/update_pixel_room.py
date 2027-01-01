#!/usr/bin/env python3
"""Generate an animated, data-driven pixel room for the Ajha1980 GitHub profile."""
import json, os, urllib.request, html
from pathlib import Path

OWNER = "Ajha1980"
REPOS = ["BUNKED", "rose_of_love", "Expense-Tracker", "expense_tracker",
         "Smart_Hostel_Complaint_Tracker", "classic", "test", "expense.tracker"]
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "pixel-room.svg"

def get_json(url):
    headers = {"User-Agent": "Ajha1980-pixel-room", "Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))

def collect_data():
    languages, commits = {}, []
    for repo in REPOS:
        try:
            for language, size in get_json(f"https://api.github.com/repos/{OWNER}/{repo}/languages").items():
                languages[language] = languages.get(language, 0) + size
        except Exception:
            pass
        try:
            for item in get_json(f"https://api.github.com/repos/{OWNER}/{repo}/commits?per_page=4"):
                message = item.get("commit", {}).get("message", "").splitlines()[0]
                if message:
                    commits.append(f"{repo}: {message}")
        except Exception:
            pass
    try:
        weather = get_json("https://api.open-meteo.com/v1/forecast?latitude=28.6139&longitude=77.2090&current=temperature_2m,weather_code,is_day&timezone=Asia%2FKolkata")
        current = weather.get("current", {})
        code = current.get("weather_code", 0)
        conditions = ("Clear" if code == 0 else "Partly cloudy" if code in (1,2) else
                      "Cloudy" if code == 3 else "Fog" if code in (45,48) else
                      "Rain" if code in (51,53,55,61,63,65,80,81,82) else
                      "Snow" if code in (71,73,75,85,86) else "Thunderstorm" if code in (95,96,99) else "Delhi weather")
        weather_text = f"DELHI  {round(current.get('temperature_2m', 0))}°C  {conditions.upper()}"
        weather_icon = "sun" if code == 0 else "cloud" if code in (1,2,3,45,48) else "rain"
    except Exception:
        weather_text, weather_icon = "DELHI  WEATHER UPDATING", "sun"
    return sorted(languages, key=languages.get, reverse=True), commits[:18], weather_text, weather_icon

def esc(value):
    return html.escape(str(value), quote=True)

def build_svg(languages, commits, weather_text, weather_icon):
    if not languages:
        languages = ["JavaScript", "CSS", "Python", "TypeScript", "HTML"]
    if not commits:
        commits = ["Ajha1980: Building something new", "BUNKED: Improving attendance tools"]
    short = {"JavaScript":"JS", "TypeScript":"TS", "Python":"PY", "HTML":"HTML", "CSS":"CSS",
             "Java":"JAVA", "C++":"C++", "C":"C", "Shell":"SH", "Jupyter Notebook":"NB"}
    palette = ["#f0d94f","#8b4bb8","#e45d3f","#327dbd","#2e9b65","#d49b43","#b56a8e","#5c9ca5"]
    books = []
    x = 710
    for i, lang in enumerate(languages[:8]):
        label = short.get(lang, lang[:5].upper())
        w = max(25, min(39, 15 + len(label)*4))
        h = 55 + (i*13 % 38)
        books.append(f'<g><rect x="{x}" y="{245-h}" width="{w}" height="{h}" fill="{palette[i%len(palette)]}" stroke="#171b2b" stroke-width="4"/><rect x="{x+4}" y="{250-h}" width="{w-8}" height="5" fill="#f6dca2"/><text x="{x+w/2}" y="{244-h/2}" text-anchor="middle" font-size="10" font-weight="bold" fill="#fff4d4" transform="rotate(-90 {x+w/2} {244-h/2})">{esc(label)}</text></g>')
        x += w + 5
        if x > 930: break
    log_lines = []
    for i, msg in enumerate(commits):
        color = "#73d68c" if i % 4 else "#f0d36f"
        log_lines.append(f'<text x="382" y="{214+i*24}" fill="{color}" font-size="14">$ {esc(msg[:34])}</text>')
    log = "\n".join(log_lines)
    books_svg = "\n".join(books)
    weather_shape = (
        '<g id="weather"><circle cx="205" cy="154" r="18" fill="#ffd94d"/><g fill="#ffd94d"><rect x="201" y="126" width="8" height="9"/><rect x="201" y="173" width="8" height="9"/><rect x="177" y="150" width="9" height="8"/><rect x="224" y="150" width="9" height="8"/></g></g>'
        if weather_icon == "sun" else
        '<g id="weather"><rect x="180" y="146" width="45" height="20" rx="8" fill="#d9e3ec"/><circle cx="194" cy="145" r="15" fill="#d9e3ec"/><circle cx="211" cy="141" r="18" fill="#d9e3ec"/></g>'
        if weather_icon == "cloud" else
        '<g id="weather"><rect x="181" y="145" width="45" height="20" rx="8" fill="#cbd7e3"/><circle cx="194" cy="144" r="15" fill="#cbd7e3"/><circle cx="211" cy="141" r="18" fill="#cbd7e3"/><g stroke="#79c9f4" stroke-width="4"><path d="M190 171l-5 12M208 171l-5 12M224 171l-5 12"/></g></g>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="960" height="540" viewBox="0 0 960 540" role="img" aria-labelledby="title desc">
<title id="title">Ankit Raj — animated pixel developer room</title><desc id="desc">A pixel-art room with scrolling GitHub commits, books for detected coding languages, Delhi weather, a moving clock, swaying plant and a sleeping, waking cat.</desc>
<defs><clipPath id="screen"><rect x="365" y="190" width="265" height="177"/></clipPath><pattern id="wall" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="#1b2238"/><rect width="32" height="64" fill="#202941"/></pattern></defs>
<rect width="960" height="540" fill="url(#wall)"/>
<!-- Window -->
<rect x="55" y="128" width="235" height="210" fill="#3d2c2a" stroke="#101523" stroke-width="10"/><rect x="69" y="143" width="207" height="180" fill="#75bdf2"/>
<path d="M171 143v180M69 233h207" stroke="#17233b" stroke-width="12"/>{weather_shape}
<rect x="50" y="331" width="245" height="15" fill="#70452f"/>
<text x="75" y="370" fill="#e9e1ce" font-size="13" font-family="monospace">{esc(weather_text)}</text>
<!-- Clock -->
<circle cx="835" cy="125" r="38" fill="#f4ead0" stroke="#111827" stroke-width="7"/><path d="M835 95v30l21 12" fill="none" stroke="#302c2a" stroke-width="6" stroke-linecap="square"/>
<path d="M835 125L835 98" stroke="#302c2a" stroke-width="5"><animateTransform attributeName="transform" type="rotate" from="0 835 125" to="360 835 125" dur="60s" repeatCount="indefinite"/></path>
<!-- Shelves and language books -->
<rect x="690" y="245" width="245" height="13" fill="#70452f" stroke="#3a2a27" stroke-width="3"/>{books_svg}
<rect x="690" y="355" width="245" height="13" fill="#70452f" stroke="#3a2a27" stroke-width="3"/>
<!-- Desk and lamp -->
<rect x="280" y="390" width="420" height="18" fill="#805034"/><rect x="300" y="408" width="15" height="95" fill="#543727"/><rect x="665" y="408" width="15" height="95" fill="#543727"/>
<path d="M320 390l35-125h35l-24 125" fill="#4c3c37"/><path d="M339 265h57v20h-57z" fill="#f2cd5a"/>
<!-- Monitor -->
<rect x="345" y="170" width="305" height="218" fill="#101522" stroke="#55566e" stroke-width="9"/><rect x="357" y="182" width="281" height="194" fill="#10131c"/>
<g clip-path="url(#screen)"><text x="380" y="204" fill="#f1d98b" font-size="14" font-family="monospace">ANKIT@GITHUB  ~/COMMITS</text><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -{max(0,len(commits)-5)*24};0 0" dur="12s" repeatCount="indefinite"/>{log}</g></g>
<rect x="470" y="388" width="55" height="24" fill="#4b5268"/><rect x="430" y="411" width="135" height="10" fill="#353b50"/>
<!-- Mug -->
<rect x="658" y="374" width="38" height="34" fill="#eee2c8"/><rect x="692" y="381" width="12" height="17" fill="none" stroke="#eee2c8" stroke-width="6"/>
<path d="M673 366q-12-15 0-25M686 366q-12-15 0-25" fill="none" stroke="#d8d8d1" stroke-width="3"><animate attributeName="opacity" values="0.2;1;0.2" dur="2s" repeatCount="indefinite"/></path>
<!-- Plant: leaves sway independently -->
<rect x="100" y="445" width="75" height="58" fill="#a45e36"/><rect x="134" y="386" width="9" height="67" fill="#258c49"/>
<g fill="#31a64f" stroke="#1a6b3b" stroke-width="2">
<g transform="translate(138 410)"><animateTransform attributeName="transform" type="rotate" additive="sum" values="-9 0 0;9 0 0;-9 0 0" dur="4s" repeatCount="indefinite"/><path d="M0 0h-55v-15h55zM-38 -15v-13h-18v13z"/></g>
<g transform="translate(140 396)"><animateTransform attributeName="transform" type="rotate" additive="sum" values="8 0 0;-8 0 0;8 0 0" dur="3.5s" repeatCount="indefinite"/><path d="M0 0h60v-15h-60zM40 -15v-13h20v13z"/></g>
<path d="M138 420h-38v-13h38zM140 431h46v-13h-46z"/>
</g>
<!-- Cat: sleeping most of the loop, wakes, blinks, stretches and settles -->
<g transform="translate(760 432)">
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 -5;0 0;0 0" keyTimes="0;0.35;0.55;0.75;1" dur="8s" repeatCount="indefinite"/>
<path d="M0 35h115v-12h-12v-12h-22v12H32v-12H17v12H0z" fill="#e8a24d"/><path d="M20 28h78v22H20z" fill="#e8a24d"/><path d="M31 17l3-17 16 14M80 14l15-13 7 20" fill="#e8a24d"/><path d="M43 33h5M61 33h5" stroke="#38251f" stroke-width="4"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.35;0.5;0.7;1" dur="8s" repeatCount="indefinite"/></path><path d="M50 37h8" stroke="#38251f" stroke-width="3"/><path d="M100 35h28v6h-28z" fill="#e8a24d"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.35;0.5;0.7;1" dur="8s" repeatCount="indefinite"/></path>
</g>
<text x="92" y="-8" fill="#e5e8ee" font-family="monospace" font-size="18"><animate attributeName="opacity" values="1;1;0;0;1" dur="8s" repeatCount="indefinite"/>Z</text>
<text x="108" y="-24" fill="#c2ccdc" font-family="monospace" font-size="13"><animate attributeName="opacity" values="1;1;0;0;1" dur="8s" repeatCount="indefinite"/>z</text>
</g>
<!-- Floor -->
<rect x="0" y="505" width="960" height="35" fill="#38261f"/><path d="M0 519h960M0 532h960" stroke="#4d3327" stroke-width="5"/>
<text x="380" y="70" fill="#f4ead0" font-family="monospace" font-size="36" letter-spacing="5">ANKIT RAJ</text>
<text x="382" y="96" fill="#78d58b" font-family="monospace" font-size="14">THE ROOM IS ALIVE • GITHUB DATA • DELHI WEATHER</text>
</svg>'''

def main():
    languages, commits, weather_text, weather_icon = collect_data()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build_svg(languages, commits, weather_text, weather_icon), encoding="utf-8")
    print(f"Updated {OUT} | languages={languages} | commits={len(commits)} | {weather_text}")

if __name__ == "__main__":
    main()
