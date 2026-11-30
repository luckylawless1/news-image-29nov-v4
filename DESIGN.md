# DESIGN — "The World Ledger: Sunday 29 November 2026" (v4, Spreadsheet Film)

Style: Lemo-Opuscar **Spreadsheet Film** (`styles/spreadsheet`,
STYLE.md read in full; TREATMENT.md written first, demo never
opened). Fresh for this competition: not Transit Map (v1), not
Satellite Briefing (v2), not Copperplate Engraving (v3).

## Contract (STYLE.md §1–4, adapted to one still)

- **Cells are the pixels, and they are wide.** The sheet grid is
  24 px × 12 px cells (≈2:1 at this scale; the style's 2.9:1 is
  its 100%-zoom film cell — here the whole day must fit one frame,
  so the sheet sits at a far zoom and the ratio tightens; declared,
  not hidden). Every painted cell holds a small faint value and
  the value chooses its fill: close up a data table, far away a
  picture.
- **The shell never leaves the frame**: title bar, toolbar strip,
  name box, formula bar, column letters, row numbers, sheet tabs,
  status bar — all drawn, generic, no product name, logo or brand
  colours (§9 brand look-alike pitfall avoided: no green ribbon).
- **The formula bar is the dialogue**: it carries the day's lead
  as a real formula, `=SEATS("PP")+SEATS("VOX")`, with the two
  referenced ranges boxed in the totals row in matching hues.
- **One hero: the selected cell** — the 184 result: thick ink
  border, marching-ants dashes, fill handle at its corner.
- **Colour means a rule fired** (§3): at most five working hues —
  sky `#bcd6f2` (sea step / PP reference), amber `#ffd98a` (land
  step), lime `#b8f25a` (a total that came in good), red `#e8382d`
  (the lead / a toll), indigo `#2a2f6c` (story marker cells) —
  plus ink `#17120a` and the shell's warm greys `#dcdbd5` /
  `#f1f0eb`. White sheet, light grey grid `#dad9d3` on white
  cells, thin dark lines on painted cells. No gradients, glows,
  shadows or translucency anywhere.
- **Type**: one hand-built 5×7 bitmap grotesque (stdlib only, no
  font files on the grader), standing in for the style's Inter.
  Roles per §4 scaled to the still: formula bar scale 2, result
  values scale 2–3, ledger text scale 1, shell scale 1. Values
  under ~6.5 px are not drawn (§9 grey-mush pitfall): the map's
  sea cells carry no glyphs, only their step fill.

## Layout (1024×1024, all px)

- Title bar y 0–20 (shell grey): left "WORLD_LEDGER — SUNDAY
  29 NOVEMBER 2026" (date, 1st naming); right three window
  squares.
- Toolbar y 20–40: a row of small drawn tool squares + one
  pressed (the grid tool).
- Formula row y 40–64: name box x 26–86 shows "N184"; formula
  bar from x 92: `=SEATS("PP")+SEATS("VOX")` scale 2 ink, the
  names PP sky-underlined, VOX amber-underlined.
- Column letters y 64–80, row numbers x 0–26 (shell grey).
- Map y 80–320: cells 24×12, cols A..AO (41) × rows 1..20,
  equirect lon −180..180, lat 84..−58 sampled per cell centre
  against the coast polygons: sea cell = sky step, land cell =
  amber step, a story's cell = indigo with its 2-digit number in
  white; the lead story's cell (Spain, 20) = red. Region names
  set in merged-cell labels on open water/land.
- Totals row y 328–368: five merged result cells, label scale 1
  over value scale 2: SPAIN PP+VOX **184** (hero, selected) |
  BLACK FRIDAY ONLINE $13.1BN +11% | KUNAR AS REPORTED 22 DEAD |
  BINANCE HACK $6.3BN | STORIES =COUNT 56. The PP (sky) and VOX
  (amber) reference boxes sit inside the hero cell's label line.
- Hours row y 376–400: label "THE DAY IN UTC" + 24 cells, one
  per hour 00–23; event cells filled: 05 KUNAR (red), 08 SPAIN
  POLLS OPEN (indigo), 19 POLLS CLOSE (indigo), 20 FIRST RESULTS
  (indigo), 23 SANCHEZ CONCEDES (red). Hour numbers under every
  6th cell.
- Ledger header y 408–420: NO. | THREAD | HEADLINE | FIGURE,
  shell-grey merged cells, ink text.
- Ledger y 420–960: 56 rows at 9.6 px pitch (row height drawn
  10 px, glyph 7 px): NO. cell (right-aligned number), THREAD
  cell filled with its thread's pale step (GULF sky, CONFLICT
  rose step, VOTES lime step, WORLD pale indigo, MONEY pale
  amber, TECH pale grey-blue, HEALTH pale green, SPORT in the
  footer band), HEADLINE cell white with ink text, FIGURE cell
  right-aligned. Thread header rows are merged dark-ink cells
  with white text ("GULF — 8", …) — 7 of them; story rows 56;
  sport notes as 4 unnumbered rows at the foot of the ledger.
  Total ledger lines: 7 + 56 + 4 = 67 × 8 px… see main.py: pitch
  is computed so the last row lands at y ≤ 958.
- Sheet tabs y 966–988: "LEDGER" (active, white), "MAP", "HOURS".
- Status bar y 988–1012 (shell grey): left "READY"; centre
  "CELLS: 56 STORIES + MAP + HOURS"; right "SUM = THE DAY —
  SUNDAY 29 NOVEMBER 2026" (date, 3rd naming). The formula bar's
  result line under the hero cell names the date a 2nd time:
  "SPAIN VOTES — RESULT, SUNDAY 29 NOVEMBER 2026".

## Self-check vs STYLE.md + DIRECTOR.md §11

- Shell present in every part of the frame; nothing floats —
  every label is a merged cell with a border (§2).
- Colour discipline: five working hues + ink + shell greys;
  every fill answers to a rule (sea/land step, thread category,
  reference hue, hero red). No grey fills on the sheet itself.
- Not the demo: locked ledger frame vs pull-out opening; no
  hidden columns, no moving cells, no colour-scale flood; the
  signature is the ledger + computed map; the ending is the
  status bar's SUM line. ≥4 of 6 axes differ (see TREATMENT.md).
- Maps pass §13: coastlines only, no borders drawn anywhere;
  Taiwan takes the same land step as the mainland coast.
- Density: 56 numbered stories + 4 sport notes + 21 story cells
  on the map + 5 totals + a 24-cell hours row — the winners'
  pattern (36–41 stories + map + timeline) exceeded.
- Determinism: fixed data only, no clock, no network, no RNG;
  two runs byte-identical (verified in sim1/sim2).

## Story rundown (56 stories; facts as reported 29 Nov 2026)

GULF
01 PACIFIC ARCHER — US disables a Palau-flagged bulk carrier in
   the Gulf of Oman for running the Iran blockade. (CENTCOM)
02 RIYADH MISSILES — coalition intercepts more Houthi ballistic
   missiles aimed at Riyadh and the Eastern Province.
03 HORMUZ MINES — two tankers struck mines near Khasab; one
   afire; US denies Iran's claim of recapturing two seized
   tankers.
04 KUWAIT DRONES — two Italian technicians killed by debris from
   intercepted drones.
05 TEHRAN VOWS — Iran vows to break the US blockade; Hormuz shut.
06 STARLINK — Washington Post: Iran used Starlink in attacks on
   US forces (in March); Musk reportedly enraged.
07 JAZAN ALERTS — Saudi danger alerts for Jazan and Khamis
   Mushait.
08 PAKISTAN TROOPS — Pakistan deploys troops to Saudi Arabia
   under the mutual defence pact; send-off ceremony Saturday.

CONFLICT
09 KUNAR BLAST — Al Jazeera reports the toll rises to 22 dead,
   147 injured; the Interior Ministry's confirmed toll stands at
   10 dead, 110 wounded. Mining explosives depot beside Shagai
   Middle School, Asadabad; negligence found.
10 MYANMAR — four airstrikes over three days kill 60+, including
    the Moe Bye wedding (21+ dead) and a Mrauk-U market.
11 UKRAINE — Russian strikes kill at least 10 across Ukraine;
    Russia claims 1,246 Ukrainian drones downed overnight.
12 ZELENSKYY — tells Al Jazeera Ukraine would halt fighting
    along the current front line to open talks; rejects a US deal
    that makes Ukraine pay for the war.
13 BERDIANSK — Ukraine strikes the Russian drone training base
    in occupied Berdiansk.
14 BLACK SEA — Ukraine proposes a Black Sea ceasefire, awaits
    Russia's response.
15 LIBYA — Ukrainian drones sink a Russian warship at Benghazi;
    the flotilla turns back; Italy warns Kyiv.
16 GAZA — two MSF staff killed by a strike outside a Gaza City
    clinic; Guterres condemns; MSF suspends the clinic.
17 WEST BANK — soldiers kill a man in a Madama raid; settlers
    burn 30 cars in Surif and assault a Spanish journalist.
18 AL-HAYYA — Hamas says Israel tried to kill Izz al-Din
    al-Hayya in Gaza City; he survived.
19 KENYA CULT — Paul Mackenzie convicted over the Shakahola
    starvation massacre, 190 dead.

VOTES
20 SPAIN RESULT (LEAD) — near-final count (~99% in, Interior
    Ministry): PP 132 seats, PSOE 116, Vox 52; PP+Vox+UPN = 184
    of 350, past the 176 needed; Feijoo to form a government;
    Vox's first role in national government since Spain's return
    to democracy. UPDATED LATE — v3 carried only the vote itself.
21 SANCHEZ CONCEDES — PM Pedro Sanchez concedes defeat (EFE via
    Reuters), ending eight years in power; pressure inside PSOE
    for him to step down as leader. NEW LATE.
22 TAIWAN — DPP nearly doubles the constituencies it controls in
    local elections; KMT's Chiang Wan-an re-elected Taipei mayor.
23 NUCLEAR YES — referendum ends the nuclear phase-out: 62% yes
    (7,434,677 vs 4,557,768).
24 TAIWAN TALKS — Taipei's Mainland Affairs Council calls for
    dialogue without preconditions.
25 CHINA — Beijing: reunification "cannot be stopped"; urges a
    pragmatic approach after the DPP gains.
26 ISRAEL — Netanyahu and Eisenkot met Sunday morning on the
    rotation offer; government deadline about a week away.
27 PALESTINE — France, the UK, Canada and five others call on
    the PA to hold elections in Q1 2027.
28 GREENLAND — Denmark's parliament votes 109–0 to grant the US
    expanded military access.
29 VICTORIA — Coalition wins the state election, ending 12 years
    of Labor rule; Jess Wilson first woman premier.
30 SWISS VOTE — voters decide on easing arms exports to 36
    Western countries; a test of neutrality.

WORLD
31 DUTERTE — ICC trial opens at The Hague: the former Philippine
    president, 81, faces crimes-against-humanity charges over
    the drug war.
32 COP31 — the Antalya talks end; the final text never mentions
    fossil fuels; Denmark, Vanuatu and Tuvalu unveil exit plans;
    the EU and 30+ others reject the pact.
33 EL NINO — rivers overflow across northern Peru and Ecuador;
    at least 34 dead in Ecuador since late August.
34 TBILISI — tens of thousands march against the government's
    turn toward Russia, two years after the disputed election.
35 TIRANA — student-led protests demanding Rama's resignation
    turn violent: tear gas, water cannon, 30+ injured.
36 LA QUAKE — M5.0 off the Los Angeles coast; 40+ aftershocks;
    airport windows shattered, a landing aborted; no serious
    injuries.
37 KAMCHATKA — M6.7 quake near Yelizovo.
38 HONDURAS — bus crash in Comayagua: 9 dead, 28 hurt.
39 ALBANESE — UN rapporteur barred by Costa Rica, held at San
    Jose airport, arrives in Mexico.
40 SEA LION — the sea-law tribunal votes 18–3 against
    Argentina's bid to halt drilling; jurisdiction ruling.

MONEY
41 BLACK FRIDAY — US online spend a record $13.1bn, +11%
    (Adobe Analytics).
42 BINANCE HACK — about $6.3bn taken in minutes; North Korea
    named as suspect; World Liberty blames Binance.
43 WORLD LIBERTY — the Trump-backed token falls about 50%.
44 FRANCE — GDP −0.2% in Q3; S&P cuts the A+ outlook to
    negative.
45 EU BUDGET — budget talks fail again.
46 GAZPROM — Gazprom and Botas extend the gas deal 3 years.
47 AMAZON — workers strike worldwide in a coordinated action.
48 US BANK FAILS — United Fidelity Bank of Indiana closed,
    $5.9bn assets, largest US failure since 2024.

TECH
49 UK CYBER — DWP confirms a deliberate cyber attack; systems
    offline; payments continued.
50 CLOUD ONE — hackers breach the US Air Force cloud platform.
51 CHINA ENERGY — Beijing builds a national real-time market
    for solar and wind power.
52 OPENAI V APPLE — OpenAI countersues, accusing Apple of
    taking trade secrets through a former employee.
53 ANTHROPIC — denies Claude is trained to sabotage work.
54 SAMSUNG — plans to show its first humanoid robot at CES.

HEALTH
55 EBOLA — Uganda begins Africa's first trial of an mRNA
    vaccine against Bundibugyo Ebola, with Moderna; no licensed
    vaccine exists for the strain.
56 MEASLES — deaths at a record low; vaccination has saved 60m+
    lives since 2000; WHO warns of gaps.

Sport notes (unnumbered): QATAR GP — Antonelli wins for Mercedes
(his 10th win of the season, already champion), Russell 2nd
(+31.476 after debris damage), Piastri 3rd, Verstappen 4th and
confirmed championship runner-up (Reuters). UPDATED LATE — v3
carried only Russell's pole. DAVIS CUP — Spain beat Britain 2–0
in the Bologna semi-final. LIBERTADORES — Palmeiras beat
Estudiantes 1–0, a fourth title. PREMIER LEAGUE — Brentford 4–0
Man Utd.

Checked and not used: Macy's 100th parade (culture, held);
Princess of Wales documentary (culture); Mike Love obituary
(culture); Japan births rise (society, kept in reserve); Europe's
€10bn human-spaceflight vote (future event); Kim Jong Un visit
signs (unconfirmed); Zelenskyy Kerch Bridge order (single weak
aggregator, uncorroborated); Iran singer flogging (single-source
aggregator); Swiss vote result (not yet reported at build time —
story 30 prints the vote, not an outcome).
