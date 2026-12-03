# T001 — 새 도감 5칸 (손님 2, 소품 1, 순간 2)

작성: Claude · 2026-12-03 · 수행: Antigravity · 검토: Codex
먼저 `AGENTS.md`와 `DESIGN_MAP.md`를 읽어요. 그림은 만들지 않아요(그림 파일이 없으면 임시 모양으로 보이게).

## 1. §4.1 도감 `DEX`에 5칸 추가

| id | cat | r | ko / en | 힌트 hk / he | 설명 nk / ne |
|---|---|---|---|---|---|
| `springtail` | guest | 1 | 유리날개 톡토기 / Glasswing springtail | 곰팡이가 조금 핀 촉촉한 병에… / In a damp jar with a little mold… | 쌀알보다 작은 반투명 청소부. 곰팡이를 갉아먹으며 톡톡 튀어요. / Smaller than a grain of rice, it nibbles mold and hops about. |
| `snail_pin` | guest | 3 | 바늘구멍 달팽이 / Pinhead snail | 비단이끼 병, 레이스 커튼 아래 아주 촉촉한 날… / A velvet-moss jar, very damp, behind the lace curtain… | 모래알 두 개만 한 호박색 껍데기. 가장 가까이 확대해야 보여요. / An amber shell the size of two grains of sand. Zoom all the way in to see it. |
| `amber_sap` | deco | 1 | 호박빛 수액 구슬 / Amber sap drop | 유목이 있는 병, 양분이 넉넉한 맑은 날… / A jar with driftwood, rich soil and a bright day… | 유목 틈에서 배어 나와 꿀처럼 반짝여요. 톡 눌러 주우세요. / Seeps from the driftwood and shines like honey. Tap to pick it up. |
| `m_prism` | moment | 2 | 아침 무지개 / Morning prism | 맑은 아침, 커튼을 활짝 열면… / On a bright morning with the curtain wide open… | 유리 곡면을 지난 햇살이 이끼 위에 작은 무지개를 띄웠어요. / Sunlight through the curved glass cast a tiny rainbow on the moss. |
| `m_fullmoon` | moment | 3 | 보름달 이슬 / Full-moon dew | 진짜 보름달이 뜬 밤, 커튼을 열고 김 서린 병을… / On a real full-moon night, curtain open, a misty jar… | 보름달빛 아래 유리 안쪽에 물방울이 은하수처럼 맺혔어요. / Under the full moon, droplets bead on the glass like the Milky Way. |

## 2. §7.7 손님 (기존 달팽이 코드와 같은 모양으로)

- `springtail`: `live && !vent && S.H > 80 && S.M > 5 && S.litter > .3` 이고 아직 없을 때, 한 시간에 확률 `.02`. `LIFE` 48. 기록 문장: 톡토기가 곰팡이를 청소하러 왔어요 / A springtail came to clean up mold.
- `snail_pin`: `live && !vent && S.H > 85 && S.curtain === 1 && hasPlant('moss_silk')` 이고 아직 없을 때, 확률 `.004`. `LIFE` 36.
- `amber_sap`: `live && (S.deco || []).some(d => d.id === 'driftwood') && jarDay() >= 5 && L > 60 && S.N > 60` 이고 아직 없을 때, 확률 `.01`. `LIFE` 72. 이것만 `discover`를 바로 하지 않아요(주워야 발견).
- 세 가지 모두 나타날 때 `reqAdd('visit')` (단, `amber_sap`은 빼요).

## 3. §7.3 곰팡이

- 병에 있는 `springtail` 한 마리마다 `dM`에서 `.06`을 더 빼요.

## 4. §14 병 만지기 — 수액 줍기

- `amber_sap`을 누르면: `S.mush`에서 지우고, 코인 +3, `discover('amber_sap')`, 말풍선 "반짝! +3 / Shiny! +3".
- 이를 위해 §13에서 손님 hit에 그 손님 객체를 같이 넣어요(식물에 `p`를 넣은 방식과 같게).

## 5. §9 진행과 보상 — 순간 두 개 (`checkMilestones`의 m_night 옆)

- `m_prism`: 실제 시각 7~10시, `S.curtain === 0`, `lightAt(now) >= 75`.
- `m_fullmoon`: 실제 시각 21~5시, `S.curtain === 0`, `fogAvg() > .2`, 그리고 실제 달의 나이가 보름 ±1일.
  - 달의 나이 = (지금 − 2000-01-06 18:14 UTC)를 일로 바꿔 29.530588로 나눈 나머지. 보름은 약 14.77일.

## 6. 임시 모양 (§11)

- 그림 파일이 없을 때: `springtail`은 흰 점 2개, `snail_pin`은 아주 작은 호박색 원(지름 3 정도), `amber_sap`은 반투명 주황 물방울. 공들이지 않아요.
- `m_prism` 조건이 맞는 동안만 이끼 위에 반투명 무지개 띠 하나(§13, 아주 단순하게).

## 확인 방법

- 콘솔에서 `__jar.S`의 값을 조건에 맞게 바꾸고 `__jar.tick(Date.now())`를 여러 번 불러 각 손님이 나오는지.
- 수액을 눌러 코인 +3, 도감 등록.
- 오류 없이 휴대폰 너비(390px)와 데스크톱에서 보이는지. `sw.js` CACHE 번호 올리기.
- 보고는 AGENTS.md 3번 형식으로.
