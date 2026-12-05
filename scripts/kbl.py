"""KBL 경기 일정·결과 → kbl.ics

KBL 홈페이지(www.kbl.or.kr)가 일정 화면에서 부르는 api.kbl.or.kr/match/list를 사용합니다.
정규시즌과 플레이오프만 넣고 D리그·EASL은 뺍니다.
경기가 끝나면 제목에 점수를 넣습니다. 예: "SK:소노(73:81)"
"""
import datetime as dt
import json
import sys
import urllib.request

API = "https://api.kbl.or.kr/match/list?fromDate={}&toDate={}&tcodeList=all"
HEADERS = {"Channel": "WEB", "TeamCode": "XX", "lang": "ko",
           "Referer": "https://www.kbl.or.kr/", "User-Agent": "sports-calendars (github.com/heee0186/sports-calendars)"}
KST = dt.timezone(dt.timedelta(hours=9))
SKIP = ("D", "EA")  # D리그, EASL


def season_range(today):
    """KBL 시즌은 9월~다음 해 5월. 비시즌(6~8월)에는 다가오는 시즌을 봄."""
    start_year = today.year if today.month >= 6 else today.year - 1
    return f"{start_year}0901", f"{start_year + 1}0610"


def fetch(frm, to):
    req = urllib.request.Request(API.format(frm, to), headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def short(name):
    # "서울 SK" → "SK", "대구 한국가스공사" → "한국가스공사"
    return (name or "").split(" ")[-1]


def esc(s):
    return str(s).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    out, b = [], line.encode("utf-8")
    while len(b) > 74:
        cut = 74
        while (b[cut] & 0xC0) == 0x80:
            cut -= 1
        out.append(b[:cut].decode("utf-8"))
        b = b[cut:]
    out.append(b.decode("utf-8"))
    return "\r\n ".join(out)


def build(games, now, calname="KBL"):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//heee0186//sports-calendars//KO",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:" + esc(calname), "X-WR-TIMEZONE:Asia/Seoul",
             "REFRESH-INTERVAL;VALUE=DURATION:PT3H", "X-PUBLISHED-TTL:PT3H"]
    stamp = now.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    n = 0
    for g in sorted(games, key=lambda g: (g["gameDate"], g.get("gameStart") or "", g["gmkey"])):
        cat = g.get("seasonCategory") or ""
        if cat.startswith(SKIP):
            continue
        away, home = short(g.get("tnameA")), short(g.get("tnameH"))
        ended = g.get("isEnded") == 1 and g.get("scoreA") is not None
        title = f"{away}:{home}({g['scoreA']}:{g['scoreH']})" if ended else f"{away} vs {home}"
        kind = g.get("seasonCategoryName") or ""
        if cat != "R" and kind:
            title += f" ({kind})"
        hhmm = g.get("gameStart") or "1900"
        start = dt.datetime.strptime(g["gameDate"] + hhmm, "%Y%m%d%H%M").replace(tzinfo=KST)
        end = start + dt.timedelta(hours=2)
        z = lambda t: t.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        desc = [f"{g.get('tnameA')} (원정) vs {g.get('tnameH')} (홈)"]
        if g.get("tv"):
            desc.append("중계: " + g["tv"])
        desc.append(kind or "정규시즌")
        lines += ["BEGIN:VEVENT", f"UID:kbl-{g['gmkey']}@sports-calendars", f"DTSTAMP:{stamp}",
                  f"DTSTART:{z(start)}", f"DTEND:{z(end)}", "SUMMARY:" + esc(title),
                  "LOCATION:" + esc(g.get("stadiumname") or ""), "DESCRIPTION:" + esc("\n".join(desc)),
                  "END:VEVENT"]
        n += 1
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n", n


def write(out, text, n):
    # DTSTAMP만 바뀐 경우에는 파일을 덮어쓰지 않음 (불필요한 커밋 방지)
    try:
        old = open(out, encoding="utf-8", newline="").read()
        strip = lambda s: "\n".join(l for l in s.splitlines() if not l.startswith("DTSTAMP:"))
        if strip(old) == strip(text):
            print(f"변화 없음 ({n}경기)")
            return
    except FileNotFoundError:
        pass
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{out}: {n}경기")


def main(folder="."):
    now = dt.datetime.now(KST)
    games = fetch(*season_range(now.date()))
    if not isinstance(games, list):
        sys.exit("KBL 응답 형식이 바뀌었어요: " + str(games)[:200])
    text, n = build(games, now)
    if n == 0:
        sys.exit("경기를 하나도 못 받았어요. 기존 파일을 그대로 둡니다.")
    write(f"{folder}/kbl.ics", text, n)
    # 팀별 파일: kbl-sk.ics 등 (파일 이름은 KBL 로고 코드)
    teams = {}
    for g in games:
        if not (g.get("seasonCategory") or "").startswith(SKIP):
            teams[g["logoH"]] = g["tnameH"]
            teams[g["logoA"]] = g["tnameA"]
    for code, name in sorted(teams.items()):
        mine = [g for g in games if code in (g.get("logoH"), g.get("logoA"))]
        text, n = build(mine, now, "KBL " + name)
        if n:
            write(f"{folder}/kbl-{code}.ics", text, n)


if __name__ == "__main__":
    main(*sys.argv[1:])
