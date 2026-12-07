"""NBA 경기 일정·결과 → nba.ics(전체) + nba-<팀>.ics(팀별)

ESPN 공개 일정 API(site.api.espn.com)를 씁니다. 정규시즌 + 플레이오프(일정이 나오면).
시간은 한국 시간으로 넣고, 팀 이름은 한글로 씁니다.
경기 전: "썬더 vs 스퍼스" (원정 vs 홈) / 끝나면: "썬더:스퍼스(116:104)"
"""
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from kbl import esc, fold  # noqa: E402  (iCal 글자 처리 공용)

BASE = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
UA = {"User-Agent": "sports-calendars (github.com/heee0186/sports-calendars)"}

KO = {
    "ATL": "호크스", "BOS": "셀틱스", "BKN": "네츠", "CHA": "호네츠", "CHI": "불스", "CLE": "캐벌리어스",
    "DAL": "매버릭스", "DEN": "너게츠", "DET": "피스톤스", "GS": "워리어스", "HOU": "로케츠", "IND": "페이서스",
    "LAC": "클리퍼스", "LAL": "레이커스", "MEM": "그리즐리스", "MIA": "히트", "MIL": "벅스", "MIN": "팀버울브스",
    "NO": "펠리컨스", "NY": "닉스", "OKC": "썬더", "ORL": "매직", "PHI": "식서스", "PHX": "선즈",
    "POR": "블레이저스", "SAC": "킹스", "SA": "스퍼스", "TOR": "랩터스", "UTAH": "재즈", "WSH": "위저즈",
}
KIND = {2: "", 3: "플레이오프", 5: "플레이인"}


def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {}
            if i == 2:
                raise
        except Exception:
            if i == 2:
                raise
        time.sleep(3)


def name(t):
    a = t.get("abbreviation", "")
    return KO.get(a, t.get("shortDisplayName") or a)


def score(c):
    s = c.get("score")
    if isinstance(s, dict):
        return s.get("displayValue")
    return s


def vevent(e, stamp):
    c = e["competitions"][0]
    teams = {x["homeAway"]: x for x in c["competitors"]}
    if "home" not in teams or "away" not in teams:
        return None, None
    away, home = teams["away"]["team"], teams["home"]["team"]
    st = c["status"]["type"]
    sname = st.get("name", "")
    if sname == "STATUS_CANCELED":
        return None, None
    A, H = name(away), name(home)
    if st.get("completed") and score(teams["away"]) is not None:
        title = f"{A}:{H}({score(teams['away'])}:{score(teams['home'])})"
    else:
        title = f"{A} vs {H}"
    if sname == "STATUS_POSTPONED":
        title += " (연기)"
    kind = KIND.get((e.get("seasonType") or {}).get("type"), "")
    note = (c.get("notes") or [{}])[0].get("headline", "") if c.get("notes") else ""
    if kind:
        title += f" ({note or kind})"
    start = dt.datetime.strptime(e["date"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
    end = start + dt.timedelta(hours=2, minutes=30)
    z = lambda t: t.strftime("%Y%m%dT%H%M%SZ")
    tv = ", ".join(b.get("media", {}).get("shortName", "") for b in c.get("broadcasts", []) if b.get("media"))
    desc = [f"{away.get('abbreviation')} {away.get('displayName')} (원정) vs {home.get('abbreviation')} {home.get('displayName')} (홈)"]
    if tv:
        desc.append("미국 중계: " + tv)
    if kind:
        desc.append(note or kind)
    lines = ["BEGIN:VEVENT", f"UID:nba-{e['id']}@sports-calendars", f"DTSTAMP:{stamp}",
             f"DTSTART:{z(start)}", f"DTEND:{z(end)}", "SUMMARY:" + esc(title),
             "LOCATION:" + esc((c.get("venue") or {}).get("fullName", "")),
             "DESCRIPTION:" + esc("\n".join(desc)), "END:VEVENT"]
    return start, lines


def calendar(events, calname, stamp):
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//heee0186//sports-calendars//KO", "CALSCALE:GREGORIAN",
           "METHOD:PUBLISH", "X-WR-CALNAME:" + esc(calname), "X-WR-TIMEZONE:Asia/Seoul",
           "REFRESH-INTERVAL;VALUE=DURATION:PT3H", "X-PUBLISHED-TTL:PT3H"]
    for _, lines in sorted(events, key=lambda x: x[0]):
        out += lines
    out.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in out) + "\r\n"


def write(path, text, n):
    try:
        old = open(path, encoding="utf-8", newline="").read()
        strip = lambda s: "\n".join(l for l in s.splitlines() if not l.startswith("DTSTAMP:"))
        if strip(old) == strip(text):
            return
    except FileNotFoundError:
        pass
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{path}: {n}경기")


def main(folder="."):
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    teams = [t["team"] for t in get(BASE + "/teams")["sports"][0]["leagues"][0]["teams"]]
    if len(teams) < 30:
        sys.exit(f"팀 목록이 이상해요: {len(teams)}팀")
    allg = {}
    for t in teams:
        evs = {}
        for stype in (2, 5, 3):
            for e in get(f"{BASE}/teams/{t['id']}/schedule?seasontype={stype}").get("events", []):
                evs[e["id"]] = e
        mine = []
        for e in evs.values():
            start, lines = vevent(e, stamp)
            if lines:
                mine.append((start, lines))
                allg[e["id"]] = (start, lines)
        if not mine:
            print(f"{t['abbreviation']}: 경기 없음 — 기존 파일 유지")
            continue
        write(f"{folder}/nba-{t['abbreviation'].lower()}.ics", calendar(mine, "NBA " + name(t), stamp), len(mine))
    if len(allg) < 100:
        sys.exit(f"경기가 너무 적어요({len(allg)}) — 전체 파일은 그대로 둡니다")
    write(f"{folder}/nba.ics", calendar(list(allg.values()), "NBA", stamp), len(allg))


if __name__ == "__main__":
    main(*sys.argv[1:])
