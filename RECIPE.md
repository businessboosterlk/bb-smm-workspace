# RECIPE: SMM Workspace, the Today screen
Kind: system
Ignore: tools/today/all.js
Live: https://businessboosterlk.github.io/bb-smm-workspace/
Last verified: 2026-12-07, by chat BB SYSTEMS HUB SMM SIGN IN 1 (the Hub panel block and its gate; the Today screen was last verified 2026-11-30 by SMM TODAY ROLE AND SEAT FIX)

Checked by `python3 ~/bb-systems/qa/recipe-check.py ~/bb-wt/smm-pillars`. A fresh chat rebuilds from this
file alone. Anything that lives only in a chat is lost: write it here or it did not happen.

## 1. What it is
The first screen Nirvana, Tiana and Hithesh open every morning in the SMM Workspace. Thulaib looked at it as
Nirvana on 30 November 2026 and said it greeted her twice, in two date formats, over three numbers nobody
could open: "that's what you call AI slop and zero qualities, right? So can you make this a proper dashboard
for my SMs?" He approved the storyboard in this folder with "YES BUILD IT" the same morning.

The rebuilt screen carries one greeting in the page header, four tiles, two worst-first rows and two panels.
Each tile names the single table it counts underneath it and is a button that opens the exact rows that made
its number. The rule the screen is built on: a figure that cannot be opened and counted does not go on it.

Live commit of the build: 32e08b2, then 10a11e9 (one date format on the sign-in card too) and 0f16f1c (this recipe and the check that holds the clock out).

## 2. Where the source lives
- The app is ONE file: `index.html`, about 920 KB, in the repo `businessboosterlk/bb-smm-workspace`.
  GitHub Pages serves branch `main` from the repository root. That branch is the true copy.
- Build worktree used for this change: `~/bb-wt/smm-pillars` on branch `smm-pillars`.
  `~/bb-smm-workspace` is the SAME repository on another branch with another sitting's edits. Never touch it.
- Data: Supabase project `yyviiwnqgphyklcoijyd`, read as anon. No schema was changed by this build.
- The Hub panel (7 Dec 2026): the fenced block `@@BB_HUB_PANEL_BEGIN@@` to `END` near the closing body tag and the
  fenced button line after the profile's pills are CAST IN by `~/bb-systems/hub-panel/cast.py`. Never edit them
  here by hand. Their source, recipe and decisions are in `~/bb-systems/hub-panel/`. Cast and committed in the
  worktree `~/bb-wt/smm-hub-panel` on branch `ship/hub-panel-smm`, which is published `main` a7683ed plus the panel.
- Design and evidence for the screen: this folder (`storyboard.txt`, `storyboard.html`, `PRIOR-ART.md`,
  `FINDINGS.md`).
- Stack note: this app is a LEGACY single-file system, not the Node and Next standard. Any cast from it says so.

There is no `Live commit:` header on purpose. This recipe lives INSIDE the repo it describes, so writing the
sha of the live commit into it changes that sha: the line can never be true of itself. Check drift this way
instead, which is what the line was for:
```bash
cd ~/bb-wt/smm-pillars && git fetch -q origin && git rev-parse HEAD origin/main   # the two must match
```

## 3. Rebuild from nothing
```bash
git clone https://github.com/businessboosterlk/bb-smm-workspace.git ~/bb-smm-rebuild
cd ~/bb-smm-rebuild
git checkout main   # or the sha named in section 1
# the whole app is index.html. There is no build step, no bundler and no package.json.
python3 -m http.server 8771
# then open http://localhost:8771/index.html and sign in with a seat PIN
```

## 4. Gates
```bash
# 1. JS syntax across every <script> block in the one file (bb-rock-solid)
python3 tools/today/cat-scripts.py
node --check tools/today/all.js

# 2. BB house style, on the RENDERED words of the new screen
python3 ~/bb-consultancy/house_style.py tools/today/today-copy.txt

# 3. AI tells on the rendered page
python3 ~/.claude/skills/bb-rock-solid/guard.py

# 4. speed, on the LIVE address, never a local copy
node ~/bb-systems/qa/speed.mjs https://businessboosterlk.github.io/bb-smm-workspace/

# 5. the app's own self test, in the browser on the live address, at 375px and at 1024px
#    runSelfTest() in the console, or add ?selftest to the URL

# 6. the Hub panel block: parity with its source, then the sign in pressed in a real browser in THIS page
#    (cast.py reads $HOME, so run the parity check through the scratch HOME in the hub-panel RECIPE.md, section 3)
node ~/bb-systems/hub-panel/test/smm-signin.mjs "$PWD"
```
What each must show:
- `node --check`: 25 blocks, 845,338 bytes, JS SYNTAX OK on 7 Dec 2026 with the Hub panel cast in (22 blocks and 727,323 bytes on 30 Nov, before it).
- `smm-signin.mjs`: 42 of 42 on 7 Dec 2026. It signs in with a stand-in, never a real password. It sends no write.
  The parity check printed PASS. Gates 4 and 5 run on the LIVE address, so they wait for the publish.
- house_style: PASS 8 of 8, on `tools/today/today-copy.txt`, which carries the rendered words of the panel titles too.
- guard.py: PASS.
- speed.mjs: PASS 11 of 11. It cannot press anything, because it lands on the sign-in card.
- runSelfTest(): ALL GREEN, 196 checks, at BOTH widths. `pass: true`, `failed: []`. Seven of those checks were added on 30 Nov and all seven were SEEN to fail on the pre-fix live page.
- `node ~/bb-systems/qa/device-views.mjs <live url>` CANNOT reach this screen: the app sits behind a seat PIN
  and the gate has no way to sign in, so it only ever measures the sign-in card. The phone view is measured by
  hand instead: at 375px the four tiles sit two by two, 173px each, and `document.documentElement.scrollWidth`
  equals `innerWidth`.

## 5. Deliver or deploy
```bash
cd ~/bb-wt/smm-pillars
git add index.html
git commit -m "<what changed, in his words>"
git push origin smm-pillars
git push origin smm-pillars:main          # Pages serves main from the root
gh api repos/businessboosterlk/bb-smm-workspace/pages/builds/latest --jq '{status,commit}'
curl -s https://businessboosterlk.github.io/bb-smm-workspace/ | grep -c "<a word from the change>"
```
Deployed only when the Pages build reports `"status":"built"` at the new sha AND the served file carries the
new words. Then open the live address in a real browser as each of the three seats and count again.

## 6. Finishing touches
- One greeting only, carried by the page header, and the `.today-hero` card deleted | why: Thulaib, "On top also it says good morning Nirvana. On the bottom also it says good morning Nirvana. That's what you call slop" | held by: index.html#todayHeaderLine
- One date format, British, everywhere a date is printed | why: one screen may not hold two date formats, and one of them was American | held by: index.html#todayHeaderLine
- The sign-in card drops the comma en-GB adds with a year, so it reads the same as the header under it | why: the card said "Monday, 30 November 2026" and Today said "Monday 30 November", two formats one after the other | held by: index.html#login-date
- Every tile is a button that opens the rows that made its number | why: a figure that cannot be opened and counted does not go on the screen | held by: index.html#bbDayOpen
- Content is scoped by the CLIENT's owner, never by a column on the row | why: `content_plans` has no `assigned_smm`, and the dead filter forced three tiles to zero on every seat | held by: index.html#S_myClientIds
- `loadProduction()` pages past 1000 rows | why: `graphic_projects` holds 1,184 and an unranged Supabase select is silently capped at 1,000, so 184 projects were invisible | held by: index.html#loadProduction
- The drawer foot button goes to the page named ON it, not to wherever the first row points | why: on a mixed list it opened the graphic board under a label that said video, and on an empty list it did nothing | held by: index.html#bbDayClose
- The drawer title counts what is ticked, not how many rows exist | why: it read "Your day, 7" when none of the seven were ticked | held by: index.html#bbDayOpen
- "Which client is waiting" prints the sum out loud and it equals the tile above | why: the two numbers must be seen to agree | held by: index.html#ta-sum
- The three meal strip MOVED below the work on Today, not deleted | why: it is the only place the meal checks live and a self-check asserts the strip is on Today | held by: index.html#meals-strip
- The 26px clock card in the left rail removed | why: Thulaib approved it. The phone and the laptop both already show the time | held by: index.html#sb-time
- The brief button stays beside the heading on a phone | why: full width made the voice toy the loudest thing on the screen, above the two jobs that need you | held by: index.html#bbb-play
- The seven daily pillar rows deployed that morning were NOT touched: same keys, same labels, same times | why: they were already live on three people's day | held by: index.html#bbGoPillars
- The Your Day panel draws the signed-in seat and nobody else; Hithesh's seven rounds no longer sit beside a head's own | why: Thulaib, "And why is Hitesh's thing showing on Nirvana? That shouldn't be the case" | held by: index.html#the columns on screen match the seat signed in
- Nirvana's title reads operations head on his pillar card and in the left rail, and `USER_ROLES.title` is the only string a screen prints | why: Thulaib, "Nirvana is not the head of social media, he's the operations head, right? So please make sure that is clear" | held by: index.html#Nirvana reads operations head
- `PILLAR_SETS` carries no role string at all, so one job title cannot be held in two places | why: the card read HEAD OF SOCIAL MEDIA while the rail four inches away read SMM | held by: index.html#two places naming one role drift apart
- The Hub sign in keeps its own Supabase client and storage key (`bb-hub-staff`); the page's `sb` stays signed out | why: the Workspace reads as anon on purpose (NO SHARED LOGIN), and a signed-in `sb` would change every table read | held by: index.html#bb-hub-staff
- The floating check-in button steps aside while the Hub panel or its sheet is open | why: pressed on 7 Dec 2026, it sat on top of the panel's Send button | held by: index.html#smm-checkin-fab
- Tiana's title was left exactly as it was and the `team_members` row for Nirvana was left exactly as it is | why: he spoke only about Nirvana, and three reads depend on that database row | held by: index.html#every seat has a title a screen can print

## 7. Cast a copy
There is no copy of this screen. It is one seat's day inside one app. If another BB app ever needs it, take the
SHAPE, not the file: a page header that carries the one greeting, tiles that each name one table and open its
rows, worst-first rows that navigate to the page that fixes the thing, and a panel that prints its own sum.
Never change: the rule that a figure must open the rows that made it, and the seat scoping through the client's
owner. The frozen master for NEW systems is `~/bb-systems/master-skeleton`, which is Node and Next: this app is
legacy and is not the master.

## 8. Not on disk
- The seat PINs. A rebuild cannot sign in without them; Thulaib or the team holds them.
- The live data. Every number in this recipe was counted from the live Supabase on 30 November 2026 and will be
  different tomorrow. The counts are evidence of that morning, not constants.
- The iOS Simulator look at the Today screen itself: Safari in the simulator lands on the sign-in card and
  signing in there writes a row into `team_login_logs`, a false record of someone's day. The sign-in card was
  looked at on an iPhone 17 Pro; Today was measured at 375px in a real browser instead.

## 9. Run costs
- 2026-11-30 | first | 3 points | storyboard, build, gates, deploy, live verification as all three seats
- 2026-11-30 | repeat | 3 points at most, not isolated | two faults on the same screen: the role wording and the Your
  Day panel. Reproduced on live, fixed, seven new self-test checks, deploy, read back as all three seats. The week
  read 79 per cent at 08:20 and 82 at 09:06, so this sitting sits inside a three point rise. Two other chats were
  running in the same window, so the share is three points at most and the start reading for this task was never
  taken. Take `cost.py start --week` next time or the figure cannot be worked out at all. This repeat was not a
  rebuild of the screen, it was two faults found on the screen after it shipped, so it does not measure whether
  the recipe saves a rebuild. What it did teach is written as L-075 and L-076 in
  `~/.claude/skills/bb-rock-solid/LANDMINES.md`: a panel that speaks for one person draws one
  person. A permission token is not a job title.
- 2026-12-07 | repeat | 3 points at most, not isolated | not a rebuild of Today: the Hub panel's one-time team sign in cast into this page. The week
  read 74 at the start and 76 before the close with other chats running. Its own costs are in `~/bb-systems/hub-panel/RECIPE.md`.
