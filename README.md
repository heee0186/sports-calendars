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

## NBA

데이터: ESPN 공개 일정 API. 시간은 한국 시간, 팀 이름은 한글. 경기 전 `썬더 vs 스퍼스`, 끝나면 `썬더:스퍼스(116:104)` (원정이 앞).

| 팀 | 구독 주소 |
| --- | --- |
| 전체 | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba.ics` |
| 그리즐리스 (MEM) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-mem.ics` |
| 너게츠 (DEN) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-den.ics` |
| 네츠 (BKN) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-bkn.ics` |
| 닉스 (NY) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-ny.ics` |
| 랩터스 (TOR) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-tor.ics` |
| 레이커스 (LAL) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-lal.ics` |
| 로케츠 (HOU) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-hou.ics` |
| 매버릭스 (DAL) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-dal.ics` |
| 매직 (ORL) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-orl.ics` |
| 벅스 (MIL) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-mil.ics` |
| 불스 (CHI) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-chi.ics` |
| 블레이저스 (POR) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-por.ics` |
| 선즈 (PHX) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-phx.ics` |
| 셀틱스 (BOS) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-bos.ics` |
| 스퍼스 (SA) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-sa.ics` |
| 식서스 (PHI) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-phi.ics` |
| 썬더 (OKC) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-okc.ics` |
| 워리어스 (GS) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-gs.ics` |
| 위저즈 (WSH) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-wsh.ics` |
| 재즈 (UTAH) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-utah.ics` |
| 캐벌리어스 (CLE) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-cle.ics` |
| 클리퍼스 (LAC) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-lac.ics` |
| 킹스 (SAC) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-sac.ics` |
| 팀버울브스 (MIN) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-min.ics` |
| 페이서스 (IND) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-ind.ics` |
| 펠리컨스 (NO) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-no.ics` |
| 피스톤스 (DET) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-det.ics` |
| 호네츠 (CHA) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-cha.ics` |
| 호크스 (ATL) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-atl.ics` |
| 히트 (MIA) | `https://raw.githubusercontent.com/heee0186/sports-calendars/main/nba-mia.ics` |

## F1

`https://raw.githubusercontent.com/heee0186/sports-calendars/main/f1.ics`

그랑프리마다 주말 전체를 덮는 종일 일정 하나(`F1 아부다비 그랑프리`)와 세션(연습1~3, 스프린트 예선, 스프린트, 예선, 결승)이 들어갑니다. 세션이 끝나면 결과(1~3위)가 붙습니다. 데이터: ESPN. 다음 시즌 세션 시간은 ESPN에 올라오는 대로 자동으로 추가됩니다.
