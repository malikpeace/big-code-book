# Big Code Book v1: a review for 2.0

Read 2026-12-03 by Consistency (all 30 chapters, with three read-only review passes and every Memento citation checked
against `origin/fable/u18-ota1` f5cbb505e). v1 is kept readable as git tag `v1`.

## The verdict in four lines
- The teaching method is good, and most of it survives.
- The Memento half is about a dead product. Roughly 70% of every "Now in Memento" panel quotes the frozen web app, and
  every native line number has moved. The fact-checks passed because the web app is frozen, not because it is current.
- It teaches reading much more than writing. The learner predicts, reads and swaps one line. He almost never writes a
  function from a blank box, and nothing checks his answers.
- The real app's languages come last. Memento is TypeScript and React Native, yet TS arrives in chapter 21, React in 22
  and running the app in 29. A reader who stopped at chapter 10 could not read `HoldToComplete.tsx`.

## What teaches well (keep)
- Predict, then run. The five tiny programs in ch1, the order puzzles in ch12, the aliasing box in ch11.
- Quick checks on EARLIER chapters (spaced retrieval), three per chapter.
- Every analogy has a "where it breaks" box with the real model, in the same chapter.
- The two lanes (any app / Memento) and "the alternative, and why Memento chose this".
- Hands-on safety: git-lab, break-it folders with a hint ladder, "this cannot touch Memento".
- The agent-supervision material (ch27 is the strongest chapter: the five-part ask, plan scoring, diff reading,
  hallucination tells) and graduation as one real change, only on Malik's word.
- Specific gems: "Did the agent understand me? / Does the code do what it says?" (ch1), "Comments rot, code does not"
  (ch13), "Deleting is theatre. Revoking is the fix" (ch19), "Types describe your code, not the outside world" (ch21).

## What teaches badly (change)
- Too long and too much per sitting: chapters run 2,000 to 3,750 words against a 2,200 cap; ch20 has ten concepts, ch22 ten.
- Terms used before they are taught: async in ch2 and ch10, TypeScript generics in ch12, `let`/`for`/`while` in ch1.
- Analogies pile up (chef, recipe, kitchen, drawers, contractor, range, valet), and two chapters stack two analogies for one idea.
- Facts that were wrong: ch1's headline bug (`"10" > 7` is true in JS; comparison converts text to a number), "exactly
  six falsy values" (ch11), "six types" with a table of seven (ch9), the HoldToComplete answer key in ch22 (no timer).
- Hard-coded counts rot ("33 migrations" is 88, "43 test files" is 1,069, "59 branches" is over a thousand).
- Writing: no em dashes, but the banned "not X, it's Y" shape recurs, and there is hype ("the most important idea in the
  book", "a rare teaching gift"). Swearing ("when it fucks up") breaks the tone.
- Built pieces nobody links: the stack-trace reader, diff trainer, journey map, three break-it folders, the v3 React
  Native Memento Jr.
- The "walk into ~/Downloads/MEMENTO" steps show the wrong code: that checkout is on an old branch (16 src folders, live has 45).

## What is missing for someone learning to code
1. Writing from blank, with automatic checks. 3 to 5 small tasks per chapter that print PASS or FAIL.
2. TypeScript and React reading from the start of the language chapters, because that is what the real files are.
3. The real spine: holding Done, traced through today's code (MEMENTO-MAP.md section 3).
4. "The agent is wrong" drills in every chapter: a short agent claim about the chapter's code, checked against the source.
5. How Memento ships today: builds vs over-the-air updates, fingerprints, server functions deployed by hand, and
   rollback per layer (git cannot undo an update already on phones).
6. Phone-side engineering: the JS thread vs the UI thread, MMKV, haptics, widgets and pushes that run while the app is closed.
7. A safe way to read live code from a phone: GitHub links pinned to a commit, plus `git show` / `git grep` on the Mac.

## Chapter by chapter, one line each
| v1 | Keep | Change |
|---|---|---|
| 1 Machine | the two questions, predict boxes | fix the comparison claim; native specimen; one program from blank |
| 2 Tap a button | relay, who pays, fake journey, draw from memory | re-trace as the Done hold; fewer terms at once |
| 3 Seventy years | "only the typist is new" | shrink; merge with 4 |
| 4 AI ate coding | five habits, claims vs checks sandbox | drop dated tables to a rabbit hole |
| 5 Files and paths | paths, recon routine, NEVER TYPE | merge with 6; read live code with git show / grep |
| 6 Terminal | anatomy, exit codes, fake shell | specimen `publish-update.sh` |
| 7 Git 1 | snapshot model, git-lab | read one real diff |
| 8 Git 2 | branch as label, conflict exercise | today's flow: lane branch, review rounds, ota1, OTA update |
| 9 JS values | label not box, `=` as "becomes" | add type annotations; `frozenDefaults.json` |
| 10 Functions | the stack, guard clauses | `tickGap(t: number): number`, the double-hold guard |
| 11 Flow, references | three moves, aliasing | write loops; `clarityCommit` reduces a fresh copy |
| 12 Async | order puzzles, "pauses one function" | make it NEED; `syncController` pull then push |
| 13 HTML/CSS | "comments rot" | fold into React Native layout (View, Text, styles) |
| 14 State/render | the loop figure, drift | add hooks; the one write gate |
| 15 Web | envelope, curl | `nativeSyncClient`; write a fetch |
| 16 Backends | dispatcher, fail closed | ai-proxy at the pin; Deno-shaped Jr server |
| 17 Databases | where clause, RLS simulator | the one real policy; real SQL in the browser (PGlite) |
| 18 Auth | token table, badServer vs goodServer | the gap is closed; server-side paid checks |
| 19 Packages | semver sandbox, revoking keys | recompute counts; EAS env and function secrets |
| 20 Deploy | stop the bleeding first | builds vs OTA, fingerprints, rollback per layer |
| 21 TypeScript | six planted errors | move to chapter 8; read real compiler errors |
| 22 React/RN | the 30-line React model | split into two chapters, earlier; fix the hold answer key |
| 23 Debugging | three kinds, real trace | Sentry, Metro errors, function logs |
| 24 Testing | 14-line runner, oracle test | read and write a Memento jest test; run one file |
| 25 Security/perf | fail-closed bouncer | split; phone performance (threads, frames, lagWatch) |
| 26 Architecture | rename-and-count | native debt specimens; merge overlap with 28 |
| 27 AI engineer 1 | nearly all of it | native diff; how review rounds work now |
| 28 AI engineer 2 | concept search, recovery map | merge with 27; OTA rollback; worktrees |
| 29 Run native | three-box diagram | move earlier as an optional Mac lab, no node_modules copies |
| 30 Graduation | the gate sentence, the rubric | today's path to phones; a menu of native starter changes with tests |
