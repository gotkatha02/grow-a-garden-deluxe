# Turn-based insect squad game (ภาค 1 ราเงากลืนป่า) — rules for Claude

The owner (Thai speaker, plays and reviews on his phone) designs an HSR-like (Honkai: Star Rail) turn-based gacha game with
chibi animal / insect heroes across many chats. Reply in Thai. Commit and push finished work to this repo; no zip files.

**This repo used to be the public mirror of Totem Legend. On 2026-12-19 the owner chose to delete Totem Legend from it and put
this game here instead.** Totem Legend's code lives on in gotkatha02/totem-legend (private) and in this repo's git history.
Never copy Totem Legend files into this repo again (its own CLAUDE.md still tells its chats to mirror here — refuse that).

## The rule that matters most: write decisions down at once
- The owner lost every hero kit once because they lived only in one chat. He was very angry. Never let that happen again.
- **DESIGN_TH.md is the source of truth.** Every decision, finished skill kit, element, rule or picture approval goes into
  DESIGN_TH.md in the same reply (and into the Claude Doc copy https://claude.ai/artifact/FpQPG1whrZkDM59YtkdzYn),
  then commit + push. Do not wait for "later".
- Original hero kits arrived 2026-12-19 from the chat that made the skill effects: `effects/<hero_id>/KIT.md` = the owner's
  prompt for that hero copied word for word (17 heroes). Those files ARE the kits — read them before any work on a hero,
  never rewrite them. `KIT_FROM_EFFECT.md` (19 sets) = move names and timings read back from the effect code, NOT the
  original kit (the effect chat had lost those prompts too). DESIGN_TH.md lists every hero with a link to its kit file and
  the ways the 4 squad kits differ from the prototype.
- `KITS_TH.md` = the kits in use (made 2026-12-19 on the owner's choice): shared numbers (basic 100% +20 energy, skill 30
  energy, ult 3 team points), the rules of each combo line, shared statuses, the table that converts HSR turn-bar mechanics
  (pull turn, SPEED −30%, extra turn) into our round system, the line of every hero, and the 19 new kits designed from the
  effect pages. The original KIT.md files still win for the 17 originals. Change KITS_TH.md only on the owner's word.
- Never ask the owner to copy or paste old chat text. If something is missing, say what you will do instead.
- Do not invent new combos or mechanics for existing heroes. The original kits (the ones he already made effects for) win.
  The build-system doc (https://claude.ai/artifact/C9Vzqbrjg9vPzCuCxF91st) had new combos — all cancelled by the owner.
- `BUILD_TH.md` (draft 2026-12-19) = skill gems (4 sockets per hero) and unique items rebuilt on KITS_TH.md. It replaces the
  old build-system doc; its talent tree was dropped. The talent tree (ผังพรสวรรค์) is a PoE-style web, the owner's choice
  2026-12-19: 126 nodes in 6 regions, 24 notables, 12 keystones (the 6 old hearts + 6 new), 40 points per hero, 5 role
  starts (another role's start is a wall), at most 2 keystones; no kit changes, no secondary lines. `tools/make_tree.py`
  builds the web and every hero's recommended path into the JSON: edit its tables and rerun, never hand-edit node lists. Gems, items and the tree
  never change a kit; when they clash, the kit wins.
  `data/build_th.json` = move tags of every hero, all 45 gems / 18 items, the talent tree, and one recommended build
  (gems, item, tree) per hero. After any change run `python3 tools/check_build.py` (must say 0 rule errors; `--md`
  prints the build list for BUILD_TH.md) and keep BUILD_TH.md and the doc tab ระบบเสริม in step with the JSON.

## Design (summary — details in DESIGN_TH.md)
- Battle: plan every hero → ACTION → heroes act in the order the player commanded → enemy phase → end of round.
  Speed only sets starting energy (spd × 0.4). Skill = own energy (prototype 30). Ultimate = 3 team points
  (start 3, +1 per round, max 5). Defend = half damage; uncommanded heroes defend. Boss telegraphs big moves.
- Each hero has ONE skill like HSR: basic, skill, ultimate, talent. The prototype still has a temporary 2nd skill
  (ฟันกวาดแถว, สายฟ้าช็อต, เตะกวาดเลน, ทุ่งแสงรักษา) — remove it only when the owner says so.
- 6 combo lines: สายแผล (DoT ripens, carry harvests) · สายส่งไม้ (follow-ups on "สัญญาณ") · สายทุบเกราะ (break → "เศษเกราะ")
  · สายมงกุฎ (hypercarry, 5 crown gems = extra action) · สายรับแทน (tank damage → "ความแค้น" → carry) · สายขบวนการ
  (5-colour insect squad lights lamps → combined finisher / mecha). Rejected: positional combos, juggles, companion line,
  exploration skills.
- New heroes: one main line (hybrids allowed), fill missing lines first, a new line needs 3 heroes at launch.
  Deliver per hero: kit (basic / skill / ult / talent) + ONE copy-paste English astra6.3 VFX prompt with a tuning panel.
- Elements (owner confirmed the cycle 2026-12-20 and asked for it in battle): 9, no reactions, only advantage. Cycle ไฟ → ลม → พิษ → ดิน → สายฟ้า → น้ำแข็ง → น้ำ → ไฟ
  (arrow points at the loser), แสง ⇄ มืด. Advantage ×1.25, disadvantage ×0.8, enemy element shown as an icon.

- UI rule (owner 2026-12-19: "กดง่าย เข้าใจง่าย ไม่รก"): main screens show pictures, icons and numbers only; tap = select,
  long-press = details; buttons at least 44 px, main button bottom-right; a line's gauge shows only when the team uses it;
  say why something can't be done. The UI design canvas (12 screens) is the plan for the next UI work: link below,
  pictures in docs/ui/, source in design/ui_canvas/ (its pictures are canvas uploads, ids in blobs.json).
  Seven Knights-style battle (owner asked 2026-12-19 "อยากได้คล้ายๆ seven knight", DESIGN_TH.md section แบบ Seven Knights;
  BUILT in index.html the same night, see "Battle HUD" under Files): 3 boards SK_* on the same canvas, docs/ui/12_sk_*–14_sk_*, made by design/ui_canvas/gen_sk.py.
  Layout only (hero row with move icons, turn list left, wave track top, tags over heads, big numbers); rules unchanged.
  Owner 22:57 "หน้าเมนูอื่นๆด้วยสิ" = go ahead with the battle screen + menus in the same style: 7 more boards (lobby on the
  iso garden, hero, team, map, summon, victory, bag frame) docs/ui/15_sk_*–21_sk_*, design/ui_canvas/gen_sk_menus.py.
  Owner OK 2026-12-19 (after 23:42, picked from 4 next-step choices) → BUILT 2026-12-20: every home.html screen and the battle
  result screen in this style (see home.html and "Result screen" under Files). Other choices left for later: real kits for
  every hero, gems/items/tree affecting battle, zones 1-2 to 1-6.

## Art and prompts
- Chibi 2D, about 2.5 heads; the SCORPION boy picture is the style / proportion / detail reference for everyone
  (thin outline, flat cel shading, matte colours, medium detail). The insect squad has no wings.
- Cut-out pictures: green #00FF00 background; green-heavy designs on magenta #FF00FF. Heroes face right, enemies face left.
- Animation (owner 2026-12-19 after the red test: "ทำเป็นรูปดีกว่าสวยดี"): still key-pose pictures snapped in code (flash, afterimage,
  squash), no more video clips; owl witch, white tiger and spider keep their clip frames. Per hero: start frame → one pose
  prompt per message → the owner's pictures → Claude fixes size and ground → effect page + battle pictures (PA in index.html).
- **Every battle stage is ISOMETRIC (owner decided 2026-12-19 23:23).** One map per zone, generated as separate pieces
  (ground + back strip + corners + front) and assembled like STAGES.garden_iso; enemy slots mirror the hero slots around the
  clearing centre (isoMirror, owner: equal room on both sides). The side-view notes below are history; garden/forest side
  views stay only as extra choices in ⚙ 🗺. Prompts: prompts/maps_island1_iso.md.
- **The battle scene (index.html stages, slots, effects layer) belongs to the maps/battle chat (owner 2026-12-19: "ของคุณคือ
  อันที่เอา").** Other chats (UI, animation) may add their parts but must not move units, slots or stages; when two versions
  clash, that chat's version wins. Always `git pull --rebase` and keep the other chats' work.
- Battle view (owner changed it 2026-12-19, reference shot): side view, heroes on the left, enemies mirrored on the right,
  open middle, zig-zag slots (SLOT_L in index.html), glow rings under the feet. Backgrounds: symmetric one-point 3D-looking
  stages made of moving LAYERS (owner 2026-12-19): he generates ONE full picture per map (prompts/maps_island1.md) and
  Claude cuts it into layers (sky/far, left side, right side, floor, foreground corners) with masks and animates them, as
  buildClearingLayers() does for the forest clearing. STAGES in index.html draws layers from assets/maps/<map>/.
  Per-piece prompts (prompts/maps_island1_layers.md) are only a fallback.
  Camera style chosen 2026-12-19: style B, LOW insect-eye camera, giant plants framing both sides, ground = bottom band
  (prompt at the end of prompts/maps_island1.md). The owner may also generate a map as separate pieces (back+ground,
  left side, right side, hanging prop, foreground grass) and Claude keys and assembles them: prompts/maps_island1_pieces_B.md. Garden (1-1) is done: assets/maps/garden/ base + feathered cut layers.
  Forest clearing (1-2) is done from pieces: assets/maps/forest/ (layers with r=[x,y,height] in STAGES.forest); it is also
  the boss stage for now. ZONE_STAGE picks the map; ?map=<name> forces one for testing.
  The isometric boards (land1 snow field, land2 castle) are playable battle stages too (owner 2026-12-19 "เอาไอโซเมตริกมาใช้"):
  isoStage() in STAGES, units stand on board cells (cells L/R/boss, cellC), placeUnits() sets every position each frame.
  ⚙ → 🗺 picks the stage (STAGE_PICK, saved as opt.stage; 'auto' = ZONE_STAGE). New iso 3D garden: STAGES.garden_iso
  built from the owner's 6 separate pieces (assets/maps/garden_iso/, prompts/maps_island1_iso.md; cellPx = stand points in picture px; glows = lantern flicker). Decided: iso for every stage. Iso forest (1-2, also the boss room for now): STAGES.forest_iso, assets/maps/forest_iso/. Iso root stream (1-4): STAGES.stream_iso (living water: S.water mask → drawWater() strip refraction + caustics +
  ripples, S.fall → drawFall() waterfall streaks; masks made from the pictures, any water stage can use them). Iso mushroom field (1-3): STAGES.mush_iso,
  assets/maps/mush_iso/. Key new pieces with tools/key_piece.py (border-connected background, so purple on magenta stays solid).
  Lots of motion (Seven Knights). **No screen shake.** **No idle camera drift** (owner 2026-12-20: heroes stay on their stand spot,
  go out to attack and come back; updateUlt() eases cam to 0,0,1 when idle). Plants / glows / motes keep their own motion.
- Every prompt = ONE copy box the owner can paste at once ("ขอเป็นพร้อมเดียว ก๊อปทีเดียว").
- New hero designs (draft until the owner approves): tools/make_new_hero_prompts.py HEROES → prompts/new_heroes.md + docs/new_hero_prompts.html
  (picture prompt + VFX prompt, one copy box each). 2026-12-21: shadow_panther (โอโบโระ, dark ninja, crown carry) and shadow_dragon (มุเมย์ มังกรเงา, wind, signal support; first a chameleon, owner said not cool);
  kits in DESIGN_TH.md. Owner asks for looks "like" famous characters: make original designs with the same vibe, never their signature features.
- Gem and unique-item icons (owner asked 2026-12-20): 7 sheets of 3×3 from tools/make_gem_item_prompts.py → prompts/gem_item_icons.md
  and docs/gem_item_prompts.html (copy page). Gem cut = kind (hexagon reshape, diamond condition, round add), colour = line.
  DONE 2026-12-20: the owner's 7 sheets are cut (tools/cut_icon_sheets.py <card>=<picture>) to assets/icons/gems/01–45.webp and
  assets/icons/items/01–18.webp (NN = order in data/build_th.json, from 1; sheets kept in assets/icons/sheets/); gemIcon() / itemIcon()
  in js/home.js and skills.html return them (img.pi, rounded, line-colour ring).
- UI art (owner asked 2026-12-20 00:40 "ขอพรอมต์เจนหน้า UI ด้วย"; 09:57 added c1 battle statuses, c2 12 keystones, c3 roles + move types): 15 prompts from tools/make_ui_prompts.py → prompts/ui_art.md and
  docs/ui_prompts.html (cards u1–u5 icon/button sheets on magenta, b1 lobby buildings on magenta, b2–b6 full 16:9 backgrounds
  for map / summon / hero / team / storeroom, b7 result pieces on magenta). Parts for the approved SK layout, not whole-screen
  mockups; no text in pictures. When sheets arrive: key and cut into assets/ui/, swap gl() glyphs, CSS button faces and screen
  backgrounds in home.html and #resv in index.html; re-measure MAPXY on the b2 map; place b1 buildings at PLACES.
  DONE 2026-12-20 10:15 (all 15 arrived): tools/cut_ui_sheets.py <card>=<picture> → assets/ui/{menu,cur,el,line,kit,lobby,status,key,role,
  result,bg}/<name>.webp (names in its GRID table; kit/card_frame = hollow card, kit/corner_r = mirrored corner). home.js: art(folder,
  name, size) img helper, eld() = painted element badge, lineIco(), CRYS/TICK/COIN, MATP materials, ROLEID role icons; PLACES = buildings
  [go, label, picture, feet x, feet y, height] with z-index = feet y; MAPXY = landmark % of the map picture inside .pmap (container
  query keeps the picture shape); .sk.pic + hpg/tm/navy = painted backgrounds; style block <style id="art"> sits AFTER <style id="sk">
  (it must win). Talent tree draws key/<node id with _>.webp and role/<start>.webp. index.html: UIART/UIIMG/uiDraw() — glyph() and
  elIcon() draw the painted picture when loaded (old paths are the fallback); result screen uses result/*.webp; .dia faces = kit/dia.

## Files
- index.html = the battle page; home.html is the lobby (canvas 1920×1080 world, cover-scaled; HUD in HTML). assets/*.webp = pictures.
- manifest.webmanifest + assets/icon-*.png = "add to home screen" (fullscreen, landscape); start_url is home.html.
- Save (localStorage `bugsquad_save_v1`, `v:1`): settings + records always; the battle only in the planning phase.
  `saveGame()` / `loadBattle()` / `boot()` near the end of index.html. If you change the battle state shape, keep loading
  old saves or bump `v` (an unknown version starts a fresh fight). The map is not restored on purpose (only the battle map
  shows the HUD and the ⚙ menu).
- Speed (owner 2026-12-19 "แลค"): the battle canvas renders at QDPR (phones start 1.5×, drops to 1× when frames are
  slow); effect iframes load one after another (cineStart / cineNext) and are visibility:hidden when idle; stage layers are
  cropped pictures placed with r=[x,y,height], never full-frame transparent pictures.
- The page removes the old Totem Legend service worker / 'tl-' caches of this address on load (end of index.html).
- Battle effects (2026-12-19): every team hero's finished effect plays live over the battle through `effects/cine.html?id=<id>`
  (one transparent iframe per team hero; the battle sends hero / mates / enemy screen positions; first `hit()` = battle damage).
  Team picker = ⚙ → 👥 เลือกทีม (1–4 of the 35 heroes, saved in opt.team). Owl witch and white tiger have their full kits
  (and clip frames for idle / hurt / death / buff in battle, assets/<id>/; white tiger also stance + counter),
  red, bear_bass, phoenix, lace_lady, betta, tiger, scorpion, lion, green, jellyfish, ox_samurai, blue, yellow, bat, crow_tengu, wolf, hyena, spider and kitsune use still pose pictures (the last 4 drawn by Codex on the owner's PC 2026-12-20, tasks in prompts/codex_poses/<id>.md, pictures in his Documents\bugsquad_art) instead of clips (owner 2026-12-19: PA in index.html, assets/<id>/, effects/<id>/ snaps between them; the next pose heroes join the PA list one by one), the squad its prototype kit,
  everyone else (29 heroes) its REAL kit from js/kits.js (2026-12-20; numbers Claude filled in: KITS_BATTLE_TH.md); heroes without a
  kit (none in ROSTER today) fall back to the generic kit from data/build_th.json move tags (genEffect).
  A link can pick the team: index.html?team=owl_witch,white_tiger.
  Hero pictures: assets/heroes/<id>.webp (cut from the effect files; replace when new sprites come). Rules for the effect
  chat: effects/HANDOFF_TH.md.
  cine.html keeps the battle's positions (fix 2026-12-20, owner saw enemies jump to the bottom when red attacked): it sets e.x0/e.y0 to the
  enemy's real spot and wraps CHAR.reset to put enemies back there and the hero back to HERO0's x/y/size, because some engines reset to their
  practice ground (e.y = e.y0 or 560) or HERO.sc = 1. Test: `python3 tools/test_cine_pos.py` (all heroes' basic/skill/ult, 0 problems).
- GPU effect layer (owner 2026-12-20 chose it over moving to Godot; DESIGN_TH.md "เอฟเฟกต์สกิลใช้การ์ดจอ"): effects/gpu.js is loaded right
  after hero.js on every effect page and in cine.html. It replaces the engine's global render() with one that runs the 2D frame
  (P.bloom held at .011 so the glow buffer fills but the blocky 2D bloom is not added), then draws the frame through WebGL with a
  3-level blurred bloom, shock-wave bending (wraps fxShock / fxRing / cineImpact) and RGB split (cineImpact / impactFrame / crits).
  Off with ?gpu=0 or localStorage vfx_gpu="0"; falls back to 2D by itself without WebGL or below 24 fps for 2 s. Tests: ?gputest=1 or
  localStorage vfx_gpu="test" (keeps frames for screenshots, no speed fallback; the sandbox has only software GL). The bundlers in the
  effect chat (make_effects.py, tools/*_bundle.py) write the gpu.js tag into new pages.
  Speed (owner 2026-12-20 "เล่นลื่นๆ"): "light" mode by default = the 2D canvas stays on screen and the GL canvas (half size,
  mix-blend-mode plus-lighter / screen) adds only the bloom; "full" mode (whole frame uploaded, bent, split) only while RIP or SPLIT
  is active. Not started on software renderers (SwiftShader, llvmpipe). cine.html caps devicePixelRatio at 1.25 for the effect layer.
  Whole game (owner 2026-12-20 "ได้"): frame() in index.html and the cine.html frame bridge draw at most 60 frames a second (FCAP; 90/120 Hz
  phones drew twice as often); battle HUD buttons have no backdrop blur (re-blurred every frame over the moving canvas); while #resv is
  shown the battle picture is held still (its blur stays cheap); the map pin bounces with translate, not margin. Measured: lobby/menus
  were already light; the battle cost is the stage pictures (maps/battle chat's, not touched).
- effects/ = the skill effects from the effect chat: effects/<hero_id>/<basic|skill|ult|talent>.html (each opens alone, with
  its tuning panel), effects/<hero_id>/KIT.md, effects/index.html (list page), effects/effects.json (hero → effect files,
  durations, hit times for wiring them into the battle), effects/README.md, enemies in effects/enemies/<id>/.
  Hero ids: red blue green yellow pink squad_finisher owl_witch bear_bass scorpion phoenix wolf betta tiger dragonfly_fairy
  giraffe hyena octopus_captain swan lace_lady bull stag_beetle pearl crane_samurai crow_tengu owl_sage kitsune ox_samurai
  bat jellyfish drill_ram sniper_f sniper_m swordsman peacock rhino armadillo spider lion white_tiger shark.
- tree.html = talent tree viewer (tap nodes, each hero's recommended tree, try your own points). It fetches
  data/build_th.json; its keyWhy() copies key_ok() in tools/check_build.py, so change both together. Its artifact copy
  (slug 0c7f46c4-15a8-407b-807d-ff103b05aec1) holds its own data/build_th.json: after a JSON or page change, republish
  with publish_files (as index.html from tree.html, as data/build_th.json from the JSON).
- skills.html = skill customization screen (pick a hero, tap a socket to put a gem or the unique item; live energy and
  rule checks, warns when a keystone of the recommended tree stops working; ▶ plays the move's effect). It fetches
  data/build_th.json and effects/effects.json; its rules come from js/build_core.js (window.BC), a copy of need_ok(),
  costs(), tree_energy() and key_ok() in tools/check_build.py: change them together and run
  `python3 tools/test_skills_page.py` (must say 0 mismatches). Its artifact copy (slug 53777d5b-f0e4-4d27-b7f1-94193503eae9)
  holds its own copies of js/build_core.js, the two JSON files and the hero pictures (assets/heroes/*.webp and
  assets/<squad id>.webp, assets/owl_witch.webp): after a change, republish with publish_files (as index.html from
  skills.html, plus any changed file at its own path).
- home.html + js/home.js = the game's entry and every out-of-battle screen (made 2026-12-19: the owner asked for in-game UI
  for the tree and the gem page, "easy to tap, easy to understand", plus every UI a game needs). Hash routes #home #heroes
  #hero-<id> #tree-<id> #team #stages #summon #bag #missions #shop #mail #options #guide (ids with hyphens). Real: heroes,
  moves, effects, gems, items, tree (tap a node → "ลงแต้ม N" takes the shortest path; tap a taken node to refund), 3 build
  sets per hero, team, island 1 enemies; every island-1 zone starts the battle (zoneOpen(): 1-1 always, the next zone after a win in the one before, from the battle save rec.z). Sample, marked "ตัวอย่าง" on the
  page and not designed yet: summon, shop, missions, currencies, materials, daily stages, gem levels (hero levels are real since 2026-12-20).
  Look (Seven Knights style, 2026-12-20): every screen is a `<section class="sk …">` with topbar() = diamond back · title · sub ·
  "? ช่วย" (HELP texts, modal() box #hlp) · currency pills (+ → shop) · diamond home; glyphs gl() are the boards' filled set
  (GLY), eld() element dots, faceBg() face crops (HSIZE/FACEP, same numbers as the battle), mcirc() magic circle. Lobby =
  the iso garden built live from assets/maps/garden_iso (GPIECE, sway) with the team standing (LSPOT) and labelled places
  (PLACES); fitWorld() covers the screen. Hero page = .hp-main grid + heroStrip(); team = .slot2 stands + .sheet picker;
  map = .parch + MAPXY + .zsheet; summon = .sum2 (banner feat/norm); bag/missions/shop/mail = .frame (vtabs, .fgrid,
  .fdet, .fgo). Big screens: zoom 1.3. Avoid old class names that still have styles (.tile .go .rc .bar .slot).
  Own save: localStorage `bugsquad_home_v1`. A stage start writes opt.team / opt.zone (boss:false, bossDirect:false) into `bugsquad_save_v1`, drops bt,
  then opens `index.html?team=a,b&main=<id>&zone=1-3&new=1`. Inside an artifact (not github.io / localhost) battle and effect links
  open the game site. Test: `python3 tools/test_home.py` (must say 0 problems). Its artifact copy
  (slug 2275a56d-2b6e-4575-be1d-c5a7d9250bf7) holds index.html (from home.html), js/*.js, data/build_th.json,
  effects/effects.json, the hero pictures, assets/enemies/<island 1>.webp, clearing / sky / icon-192: after a change,
  republish with publish_files (as index.html from home.html, plus any changed file at its own path).
- js/build_core.js = window.BC: build rules (needOk, costs, treeEnergy, keyWhy, validate, pickWhy) copied from
  tools/check_build.py, and tree tools (startOf, pathTo, refund, planNode). Used by skills.html and home.html; tree.html
  still has its own keyWhy().
- index.html hooks for home.html (2026-12-19): 🏠 button #bHome → home.html; ?zone=1-1…1-6 picks the zone; ?boss=1 = zone 1-6 straight into the boss room (bossDirect); ?new=1 skips the
  saved fight; ?main=<id> sets BT.main (★ main hero, saved as opt.main; home.html's team screen picks it); the link options
  are removed from the address after boot (a reload resumes from the save).
- Builds in battle (owner 2026-12-20): index.html loads js/build_core.js + data/build_th.json (BREADY) and builds BLD[id] from
  home.html's current set (bugsquad_home_v1) or the recommended build: tree stats (bStats), keystones (Ky), gems per slot (Gm),
  item (It), costs (BC.costs → skCost/ulCost/basicGain). Every hit of a commanded move goes hitFoe() → hitOne() (reshape
  gems, dmgMul/armMul, after-hit gems, items); raw hits use hitFoe0(). CTX = the move being done (set in doMove(), which
  wraps doMove0()). heal()/shieldTo()/tauntBy()/takenMul()/defMul()/woundTurns()/harvest() carry the rest. Not in battle yet
  (do nothing at all): BOFF_G = ไฟสำรอง, ธาตุแปร (the line gems/items work since 2026-12-20). Tests: window.__B, window.__BLD.
- Line mechanics (2026-12-20, block "combo-line mechanics" in index.html, before the ult cut-in helper): wounds of many kinds
  f.wds {kind:{r,left,o,nm,st}} (wList/woundOn/ripen/harvest/harvestAll), signals + follow-ups (sendSignal/followUp/followTail,
  depth guard FDEPTH), armour break → f.brk rounds then grows back + giveShard() to mainHero() (BT.shards ≤ 6, kit.onShard),
  crown BT.crown {h,g} (addGems/useGems/crownTo; 5 gems → BT.xq extra action), extra action = phase 'extra' (askExtra, the
  #cards click resolves BT.xres, #cards.xpick glows; auto uses aiPick), grudge (grudgeAdd/grudgeSend/grudgeToTank, h.gb = the
  main hero's next-attack bonus), slowOn (boss big move → f.delayed / f.keepBig), numbOn stacks (numbMul), shields h.shs
  [{v,left,o,hard}] (shieldAdd/shAbsorb/shSync, total ≤ 60%), buffs h.bf / f.bf {k:'atk'|'taken'}, marks f.mk / h.mk (chips).
  Talents listen to emit(event, e) (hit break kill harvest ripe wound follow signal shard grudge gemsUsed extraStart extraDone
  aim aimBig struck foeAct hurt dying heal absorbed moveDone used roundStart roundEnd); timed work goes to later() and runs in
  flushLater() after each move / enemy hit / round start / round end. Kits get the API object G (window.__G in tests).
  js/kits.js = window.KITS_MAKE(G) → kits {desc, b, s1, u, follow, onSignal, onShard, onGrudge, on, init, chips, ai}; doMove0()
  pays costs then calls the kit. Test helpers in the chat's work dir: kt.py (auto teams), xt*.py (extra action / signals).
- Zones (owner 2026-12-20 "เกาะ 1 ครบ 6 โซน"): js/foes_i1.js = window.FOES_MAKE(F) → {EN, ZONES, AI}: island-1 enemies for 1-2…1-6
  (numbers from DESIGN_TH.md tables), ZONES[id] = {name, stage, waves, boss:{kind, escort}}, AI[kind] = intent(f,i) + passives (onHit,
  onBreak, onDeath, roundEnd, atkMul, hitMul, prio, init, mark). Zone 1-1 keeps its old code in index.html. In index.html: FA = the enemy
  API (filled in the foe block before `let ATKI`), FAPI proxy, zoneDef()/zoneWaves(), ZONE (saved as opt.zone and bt.zone), newFoes()
  builds waves or the boss stage (mkBossStage: queen BT.boss[0] + escorts 1–4, bossXY() stands her behind them; foePos/foesNow know
  it), foeDo() runs AI intents (one/multi/lane/row/summon/self), heroWoundTick() = wounds and slow on heroes (h.hw, h.mk.hslow → only
  defend), autoTarget() in the boss room: cocoon → butterfly → root guards → queen. Records per zone: REC.z[zone] {win, best, stars} (REC.win/best stay for 1-1,
  REC.boss for the boss). 1-6 = one wave then the boss room; enemy shields (FA.foeShield) do not stack. Result "ด่านต่อไป" → index.html?zone=<next>&new=1. 1-5 and 1-6 borrow mush_iso / forest_iso until their maps
  exist (ZONE_STAGE). New enemy kinds need an ATK_STYLE entry. Test: the chat's work dir zt.py "<zones>" "<team>" <max rounds>.
- Hero levels (owner 2026-12-20 "ระบบเลเวลฮีโร่"; DESIGN_TH.md "ระบบเลเวลฮีโร่"): js/level.js = window.LV, loaded by home.html and
  index.html before their own script. localStorage `bugsquad_lv_v1` = {v:1, h:{id:{lv,exp,asc}}, inbox:[rewards], max:false}
  (missing hero = Lv 1 asc 0; max = the options test switch, every hero Lv 80 asc 6). LV.need/cap/get/mul/pts/keys/socks/sockAsc,
  gain/room/canAscend/ascend, win(ids, zone, first) → EXP to the team + reward into the inbox, takeInbox(), ZONE (recommended level,
  EXP, first / again rewards), BOOK, ASC costs, cutTree()/active(H, set) = the part of a build set the level allows (tree points =
  lv/2 taken in the set's order, keystones at asc 2/4, sockets: basic asc 1, 2nd skill asc 2, ult asc 3). js/build_core.js planNode()
  asks BC.lim(h) for {pts, keys, why} when a page sets it (home.html does; skills.html / tree.html keep 40 / 2). home.js: lvSet() /
  lvCosts() / lvLim() / lvSheet() (level sheet in #hlp), ACT lvOpen/lvBook/lvFill/lvAsc/lvMax, start() puts the inbox into S.mat /
  coins; the set stays the plan (extra tree nodes drawn dashed, locked sockets .sk2.lk). Battle: mkBuild() uses LV.active() and
  drops keystones whose needs fail; lvM(h) multiplies hero damage in hitFoe0() and woundTickMul() and divides damage taken in
  hurt(); checkWave() calls LV.win() → BT.lvRes → result screen .lvb (level, ▲ when up) and .rwd (EXP, coins, books, stones).
  Daily stages (2026-12-20): LV.DAILY {exp, stone} × 3 tiers, ZONE['d-exp-1'…'d-stone-3'] (daily, tier, again reward), DPER = 3 paid
  wins a day per kind (LV.today() local date, LV.dailyLeft(kind); LV.win() stops paying after that, EXP still comes); their enemies /
  maps are ZONES['d-…'] in js/foes_i1.js (tag = short HUD name, daily:1); home.js dailyPanel() (map → ประจำวัน), ACT dpick / dfight;
  open after the first 1-1 win. waveHTML() draws as many dots as the zone has waves (boss mark at the end for 1-6).
  Tests: `python3 tools/test_level.py` (must say 0 problems); test_home.py turns the test switch on first. Balance sims in the chat's
  work dir: bal.py <zone> <team> <lv> <asc> <max rounds> [runs] [spd] (sets __B.BT.spd = 8), bossl.py (boss log).
- Story scenes (owner 2026-12-20; DESIGN_TH.md "ฉากเล่าเรื่องเกาะ 1" has every line): js/story.js = window.STORY, loaded by index.html
  and home.html. SC[zone] = {title, pre, post (+ boss, ph2, free, ph3 for 1-6)} of [speaker, text]; WHO = speaker → [name, colour, picture,
  side L/R] (Pink = a drawn butterfly until she has a picture). STORY.play(z, part) → Promise (its own overlay #story + injected CSS: two
  standing pictures, name plate, text box with letters running in, tap = next, ข้าม = skip); need(z, part) = has it, not seen, not
  switched off, not an automated browser (tests skip scenes unless localStorage bugsquad_story_v1.force or ?story=1);
  storage bugsquad_story_v1 = {v:1, seen:{'1-3:pre':1}, off}. Battle: storyRun()/storyQ() before checkWave() (BT.storyHold stops
  autoPlan); boot() plays pre (+ boss in the boss room), checkWave() plays boss when the queen's wave starts and post before the result,
  the queen / cocoon AI queue ph2 / free / ph3 with FA.story() and runAction() plays the queue after each move. home.js: book button
  in the zone sheet (ACT storyPlay, ending only after a win), options switch (ACT storyOff). Test: `python3 tools/test_story.py`.
- Sound (owner 2026-12-20 picked "เสียงในเกม"; DESIGN_TH.md "เสียงในเกม"): js/sfx.js = window.SFX, synthesised recipes (fallback) with
  WebAudio: R = {name: [length, recipe(B, o), min gap]} drawn with builder B (tone, nz, bell, chime, pluck, grains, thump,
  boom, arp), VOL = level trims (measured as a phone speaker plays them: 350 Hz–9 kHz, keep mids in every hit), chain = trim → compressor
  → tanh soft clip; SFX.play(name, {pan, vol, pitch, rand, crit, big, n, col, stars, force}), SFX.set(sfx|bgm|mute) saved in localStorage
  bugsquad_audio_v1, SFX.BOARD = the test board, SFX.render() = offline render for tests. Sound starts after the first tap of a page.
  Music: BGM {lobby, battle, boss, story} = [file, loopStart, loopEnd] (null until the owner sends songs; put them in
  assets/audio/bgm/<id>.m4a), SFX.music(name) crossfades, a track without a file keeps what is playing, story scenes borrow 'story'.
  Prompts: tools/make_music_prompts.py → prompts/music.md + docs/music_prompts.html (≤200 characters each, for Suno-style generators).
  Battle: js/sfx_battle.js = window.SFX_BATTLE(A), called inside the battle script just before boot() with A.wrap() (swaps emit,
  playUlt, lightLamp, shieldAdd, enemyStrike, showResult, showTip for versions that also play sounds) and A.BT/hero()/heroEl/ENFX/isBoss();
  one line in cine() calls SFXB.cine(h, slot) for the wind-up (the kits keep their own copy of cine). ⚙ menu #bSnd = sound on/off.
  Real recordings (owner 2026-12-20 "อยากได้เสียงที่สมจริง"): tools/make_sfx_samples.py <packs folder> trims, levels (phone band) and encodes
  free packs (Kenney / OpenGameArt CC0, Meta "Oculus Audio Pack 01" CC BY 4.0 — its credit must stay in CREDITS_AUDIO.md and the sound board)
  into assets/audio/sfx/<key>_<n>.m4a + js/sfx_smp.js (keys, layers per sound [key, gain, when big/crit, at], syn = keep the synth part too);
  sfx.js loads them after the first tap and plays layers when loaded, else the synth recipe; ⚙ options switch "เสียงจริง" (localStorage
  bugsquad_sfx_real). tools/level_sfx.py re-levels against the synth (writes tools/sfx_trim.json, rebuilds). Packs are cloned from GitHub
  (zuujis-cc0/opengameart-*sound-effect*, facebookincubator/meta-open-sound) — kenney.nl / opengameart.org are not reachable from the sandbox.
  Menus: the sound block in js/home.js (SND_ACT = sound per action, SND_OUT = before/after checks that say "no" when a tap did nothing,
  sndRows() in options, sndBoard(), goFight() waits 260 ms so the start sound is heard). Test: `python3 tools/test_sfx.py` (0 problems).
- Enemy attack effects (owner 2026-12-20): enemyPhase() awaits enemyStrike(i, heroes, big) → damage at impact; styles per
  kind in ATK_STYLE (lunge, charge, hop, pebble, slime, tendril, beam; big move = wave), drawn by drawEnFx() after the units,
  enemy body moves by foeAtkOffset() inside clSlot(). New enemies: add their kind to ATK_STYLE.
- Elements in battle (2026-12-20): elMul(attacker el, defender el) in hitFoe0() (CUR's element; wound ticks use the wound
  owner's) and hurt() (ATKI's element); ▲/▼ in the damage text = advantage/disadvantage, drawn as a triangle by drawPops().
- Battle tags (UI design step 1, owner OK 2026-12-19): enemy tag in clSlot() = element icon (elIcon, TAGG glyph paths) +
  HP/armor plate, intent bubble with the target hero's face (heroImg), status chips via tagChips() (wound + ripeness, numb,
  ant crown, armor broken); names only on leaders/bosses. Hero tag over the head: heroTag() (element, HP, white shield end,
  grudge bar, chips stripes / stance / defend), queued by clUnit() into HTAGS and drawn after the units in drawClearing().
- Battle HUD (Seven Knights style, built 2026-12-19): #info = stage · round · squad lamps (#squad inside it); #wave = wave
  track (boss room: "บอส"); #queue = this round's order (left; fitCards() hides it when the hero row does not fit, then
  shrinks the row); #topR home / ⚙ diamonds; #sideR auto · x1/x2 · #bFast skip effects (opt.fast, cine() and playUlt()
  play only the hit); #cards = heroRowHTML(): face (data-k b) + skill (s1, s2 for the squad) + ult (u) icons per hero,
  tap = command, tap again = cancel, long-press 450 ms = showTip(); cmdWhy() says why a move can't be used; #bFinish above
  ACTION when all lamps are lit; #mvName = mvBanner() move banner; big slanted numbers in drawPops(). effects/cine.html
  hides its own #hud (move name + phase chips) because the battle has mvBanner(). Tests click
  `#cards .hm:nth-child(N) [data-k="..."]`. Keep all of this when changing battle UI.
- Result screen (board SK_Result, 2026-12-20): checkWave() awaits showResult('win'|'boss'|'lose') → #resv (wings, stars by the
  stage rule, every zone: ≤12 rounds 3, slower 2, big ant escaped 1 (1-1); crown for the boss; records instead of rewards; DMG = each hero's
  damage this fight, counted in hitFoe() for CUR and in the wound tick for the wound's owner f.wd.o; BT.t0 = fight start).
  It waits for the player: #rvAgain restarts, the other buttons open home.html#stages / #team. Auto is saved as opt.auto
  (home.html's team screen can set it). tools/test_save.py taps #rvAgain; tools/test_home.py looks for `.slot2 .mrib`.

## Testing and publishing
- Serve: `python3 -m http.server 8765` in the repo; Playwright with `/usr/bin/google-chrome --no-sandbox`.
  `window.__dbg()` returns the battle state (phase, round, hp, energy, lamps, foes, intents, records, last save time).
  `tools/test_save.py` = save / resume / records test.
- Check visual changes with screenshots (desktop 1280×720 and phone 844×390) before calling them done.
- Push to main → GitHub Pages serves https://gotkatha02.github.io/grow-a-garden-deluxe/ in a minute or two. Keep `.nojekyll`.
  `git pull --rebase` before pushing.

## Links
- Design record (Claude Doc): https://claude.ai/artifact/FpQPG1whrZkDM59YtkdzYn
- Prototype artifact: https://claude.ai/artifact/LSQSCE7bpRdnhdseyirHvy
- Owl witch motion plan: https://claude.ai/artifact/QoNUKXyWN9ZnnrTv5pZGeh
- Talent tree viewer: https://claude.ai/artifact/2YWLfw7G9mmjvXQEd9iLXa · https://gotkatha02.github.io/grow-a-garden-deluxe/tree.html
- Game home (lobby and every menu): https://claude.ai/artifact/5FoY5pc6St3BixW7JoF2hL · https://gotkatha02.github.io/grow-a-garden-deluxe/home.html
- UI design canvas (which screens the game needs, how each looks): https://claude.ai/artifact/Tq5Xf9ENbEdDWwWaazfZpM · pictures docs/ui/
- Skill customization page: https://claude.ai/artifact/BJoBQ7FVpK4yoikQGRZZFW · https://gotkatha02.github.io/grow-a-garden-deluxe/skills.html
