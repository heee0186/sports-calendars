# sports-calendars

내 캘린더 앱에서 구독하는 스포츠 경기 일정(iCal) 피드입니다. GitHub Actions가 매일 여러 번 새로 받아 갱신합니다.

| 리그 | 구독 주소 | 내용 |
| --- | --- | --- |
| KBL | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl.ics` | 정규시즌·플레이오프·오픈매치 (D리그·EASL 제외) |
| KBL 원주 DB | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-db.ics` | 그 팀 경기만 |
| KBL 울산 현대모비스 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-hd.ics` | 그 팀 경기만 |
| KBL 부산 KCC | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-kcc.ics` | 그 팀 경기만 |
| KBL 안양 정관장 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-kgc.ics` | 그 팀 경기만 |
| KBL 수원 KT | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-kt.ics` | 그 팀 경기만 |
| KBL 창원 LG | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-lg.ics` | 그 팀 경기만 |
| KBL 대구 한국가스공사 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-pega.ics` | 그 팀 경기만 |
| KBL 서울 SK | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-sk.ics` | 그 팀 경기만 |
| KBL 고양 소노 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-sono.ics` | 그 팀 경기만 |
| KBL 서울 삼성 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/kbl-ss.ics` | 그 팀 경기만 |

- 경기 전: `SK vs 소노` (원정 vs 홈)
- 경기 후: `SK:소노(73:81)` (원정:홈(원정 점수:홈 점수))
- 장소와 중계 채널은 일정 설명에 들어 있습니다.
- 데이터 출처: KBL 홈페이지가 쓰는 일정 API. 공식 공개 API가 아니라 바뀌면 갱신이 멈출 수 있습니다. 갱신이 실패하면 기존 파일은 그대로 남습니다.
