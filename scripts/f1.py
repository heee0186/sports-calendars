"""F1 그랑프리 일정·결과 → f1.ics

ESPN 공개 API(site.api.espn.com)의 시즌 일정. 그랑프리 하나마다
  - 주말 전체를 덮는 종일 일정 1개 ("F1 아부다비 그랑프리")
  - 세션마다 시간 일정 1개 (연습1~3, 스프린트 예선, 스프린트, 예선, 결승) + 끝나면 결과
를 넣습니다. 세션에는 내 캘린더 앱이 읽는 표시를 붙여서 그랑프리 덩어리 안에 묶어 보여 줍니다:
  X-DC-PARENT (그랑프리 UID), X-DC-SHORT (짧은 이름), X-DC-RESULT (결과)
다른 캘린더 앱에서는 제목만 보이므로 제목에도 그랑프리 이름과 결과를 넣습니다.
"""
import datetime as dt
import json
import sys
import time
import urllib.request

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from kbl import esc, fold  # noqa: E402

URL = "https://site.api.espn.com/apis/site/v2/sports/racing/f1/scoreboard?dates={}&limit=100"
UA = {"User-Agent": "sports-calendars (github.com/heee0186/sports-calendars)"}
KST = dt.timezone(dt.timedelta(hours=9))

GP = [("Abu Dhabi", "아부다비"), ("Bahrain", "바레인"), ("Saudi", "사우디아라비아"), ("Australia", "호주"),
      ("Japan", "일본"), ("Chin", "중국"), ("Miami", "마이애미"), ("Emilia", "에밀리아로마냐"), ("Monaco", "모나코"),
      ("Barcelona", "바르셀로나"), ("Madrid", "마드리드"), ("Spanish", "스페인"), ("Spain", "스페인"), ("Canad", "캐나다"),
      ("Austria", "오스트리아"), ("British", "영국"), ("Belgi", "벨기에"), ("Hungar", "헝가리"), ("Dutch", "네덜란드"),
      ("Ital", "이탈리아"), ("Azerbaijan", "아제르바이잔"), ("Singapore", "싱가포르"), ("United States", "미국"),
      ("Mexic", "멕시코"), ("Paulo", "상파울루"), ("Brazil", "상파울루"), ("Las Vegas", "라스베이거스"), ("Qatar", "카타르"),
      ("Portug", "포르투갈"), ("Turk", "튀르키예"), ("Türk", "튀르키예")]
SESSION = {"FP1": ("연습1", 60), "FP2": ("연습2", 60), "FP3": ("연습3", 60), "SS": ("스프린트 예선", 45),
           "SR": ("스프린트", 45), "Qual": ("예선", 60), "Race": ("결승", 120)}
DRIVER = {"Verstappen": "베르스타펜", "Hadjar": "하자르", "Norris": "노리스", "Piastri": "피아스트리", "Leclerc": "르클레르",
          "Hamilton": "해밀턴", "Russell": "러셀", "Antonelli": "안토넬리", "Alonso": "알론소", "Stroll": "스트롤",
          "Gasly": "가슬리", "Colapinto": "콜라핀토", "Ocon": "오콘", "Bearman": "베어먼", "Albon": "알본", "Sainz": "사인츠",
          "Hulkenberg": "휠켄베르크", "Hülkenberg": "휠켄베르크", "Bortoleto": "보르톨레토", "Lawson": "로슨",
          "Lindblad": "린드블라드", "Perez": "페레스", "Pérez": "페레스", "Bottas": "보타스", "Tsunoda": "쓰노다",
          "Doohan": "두한"}


def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception:
            if i == 2:
                raise
            time.sleep(3)


def gp_name(e):
    n = e.get("name", "") + " " + e.get("shortName", "")
    for key, ko in GP:
        if key.lower() in n.lower():
            return ko
    return e.get("shortName") or e.get("name", "")


def driver(c):
    a = c.get("athlete") or {}
    full = a.get("displayName") or a.get("shortName") or ""
    last = full.split(" ")[-1] if full else ""
    return DRIVER.get(last, a.get("shortName") or full)


def result(comp, abbr):
    st = (comp.get("status") or {}).get("type") or {}
    if not st.get("completed"):
        return ""
    cs = sorted([c for c in comp.get("competitors", []) if c.get("order")], key=lambda c: c["order"])
    if not cs:
        return ""
    if abbr in ("Race", "SR"):
        top = cs[:3]
        return " · ".join(("우승 " if i == 0 else f"{i + 1}위 ") + driver(c) for i, c in enumerate(top))
    if abbr in ("Qual", "SS"):
        return " · ".join(f"{i + 1}위 " + driver(c) for i, c in enumerate(cs[:3]))
    return "1위 " + driver(cs[0])


def build(events, stamp):
    z = lambda t: t.strftime("%Y%m%dT%H%M%SZ")
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//heee0186//sports-calendars//KO", "CALSCALE:GREGORIAN",
           "METHOD:PUBLISH", "X-WR-CALNAME:F1", "X-WR-TIMEZONE:Asia/Seoul",
           "REFRESH-INTERVAL;VALUE=DURATION:PT3H", "X-PUBLISHED-TTL:PT3H"]
    n = 0
    for e in sorted(events, key=lambda e: e["date"]):
        if ((e.get("status") or {}).get("type") or {}).get("name") == "STATUS_CANCELED":
            continue
        name = gp_name(e)
        circuit = (e.get("circuit") or {}).get("fullName", "")
        comps = sorted(e.get("competitions", []), key=lambda c: c["date"])
        if not comps:
            continue
        starts = [dt.datetime.strptime(c["date"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc) for c in comps]
        d0, d1 = starts[0].astimezone(KST).date(), max(starts).astimezone(KST).date()
        uid = f"f1-gp-{e['id']}@sports-calendars"
        title = f"F1 {name} 그랑프리"
        out += ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{d0:%Y%m%d}",
                f"DTEND;VALUE=DATE:{d1 + dt.timedelta(days=1):%Y%m%d}", "SUMMARY:" + esc(title),
                "LOCATION:" + esc(circuit), "X-DC-KIND:group", "END:VEVENT"]
        for c, st in zip(comps, starts):
            abbr = (c.get("type") or {}).get("abbreviation", "")
            short, mins = SESSION.get(abbr, (abbr, 60))
            res = result(c, abbr)
            summ = f"F1 {name} {short}" + (f" · {res}" if res else "")
            out += ["BEGIN:VEVENT", f"UID:f1-{e['id']}-{abbr}@sports-calendars", f"DTSTAMP:{stamp}",
                    f"DTSTART:{z(st)}", f"DTEND:{z(st + dt.timedelta(minutes=mins))}", "SUMMARY:" + esc(summ),
                    "LOCATION:" + esc(circuit), f"X-DC-PARENT:{uid}", "X-DC-SHORT:" + esc(short),
                    "X-DC-RESULT:" + esc(res), "END:VEVENT"]
            n += 1
    out.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in out) + "\r\n", n


def main(folder="."):
    now = dt.datetime.now(KST)
    stamp = now.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    events = {}
    # 올해와 내년 (12월에 끝나는 시즌 + 3월에 시작하는 다음 시즌)
    for y in (now.year, now.year + 1):
        for e in (get(URL.format(y)) or {}).get("events", []):
            events[e["id"]] = e
    text, n = build(list(events.values()), stamp)
    if n == 0:
        sys.exit("세션을 하나도 못 받았어요. 기존 파일을 그대로 둡니다.")
    path = f"{folder}/f1.ics"
    try:
        old = open(path, encoding="utf-8", newline="").read()
        strip = lambda s: "\n".join(l for l in s.splitlines() if not l.startswith("DTSTAMP:"))
        if strip(old) == strip(text):
            print(f"변화 없음 ({n}세션)")
            return
    except FileNotFoundError:
        pass
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{path}: 그랑프리 {len(events)}개, {n}세션")


if __name__ == "__main__":
    main(*sys.argv[1:])
