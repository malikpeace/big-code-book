# BIG CODE BOOK 2.0: the plan

Status: DRAFT for Malik's reaction, 2026-12-03. Written by Consistency. The sample (this outline, chapter 1 and chapter 2)
is in `v2/`. Nothing in v1 is replaced until Malik reacts. v1 stays readable as git tag `v1`.

Inputs: `research/REVIEW-V1.md` (what v1 does well and badly), `research/MEMENTO-MAP.md` (today's Memento, end to end),
`research/MEMENTO-PIN` (the pin: `origin/fable/u18-ota1` f5cbb505e, update 105, app 1.1).

## The goal
Teach Malik to code. Memento is the running example, not the subject. At the end he can:
1. read a Memento file and say what it does, in plain words;
2. follow one hold of Done from the screen, through state, saving, sync and the server, to the reminder engine, and back;
3. spot when an agent is wrong, and prove it from the code;
4. make one small change himself, on a branch, on his word.

## What stays from v1, and why
- **One sitting per chapter.** Now 35 to 45 minutes, not 45 to 60: v1 chapters ran long, and a shorter sitting gets done.
- **Predict, then run.** It is the fastest way to find the gap between what you think the code does and what it does.
- **Three quick checks on earlier chapters**, answers hidden. Retrieval is the cheapest way to make things stick.
- **Every analogy is replaced by the real model in the same chapter** (the "where it breaks" box).
- **The tags** NEED / ENGINEER / RABBIT HOLE. Rabbit holes stay collapsed and skippable.
- **Two lanes**: ANY APP on the left, MEMENTO on the right, never mixed in one paragraph.
- **Memento Jr** for every exercise that changes code. The real Memento repo is never touched until graduation.
- **Graduation** is one real, supervised change, only on Malik's word at that moment.
- **Ask the agent why**, now with a second step: check one thing it said against the code.

## What changes, and why
1. **Pinned to today's app.** Every Memento example comes from the React Native app and the Supabase server at the pin.
   The web app appears only as history. Why: v1's examples were accurate about a product that no longer ships.
2. **Citations by name and link, not line numbers.** Each quote has a GitHub link pinned to the commit (so it opens on
   the phone and never moves) and the name to search for. A script re-checks every quote against the pin before a
   chapter ships. Why: every v1 native line number had moved within weeks.
3. **TypeScript from the first language chapter.** Types are taught as the part of the code the compiler checks, next
   to the values themselves. React arrives by chapter 14, not 22. Why: every real Memento file is TypeScript and React.
4. **Write, don't only read.** Every chapter has 3 to 5 "write it" boxes that print PASS or FAIL. Why: reading code
   and writing code are different skills, and v1 trained only the first.
5. **The spine is holding Done.** Chapter 2 traces it end to end; later chapters zoom into one stop each, with the same
   map. Why: it is the thing Memento's people do every day, and it touches every layer.
6. **An "agent is wrong" drill in every chapter.** A short claim an agent might make about the chapter's code; Malik
   checks it and says true or false, with the line that proves it. Why: this is the skill he uses daily.
7. **How Memento ships now**: store builds vs over-the-air updates, fingerprints, functions deployed by hand, rollback
   per layer. Why: v1 taught the web app's deploy, which is frozen.
8. **Counts as commands.** "Run this to count the migrations" instead of "Memento has 33 migrations". Why: counts rot.
9. **Voice.** Plain, direct, no swearing, no hype, no "not X, it's Y". Short paragraphs that read well on a phone.
   1,500 to 2,200 words of prose per chapter, hard cap.

## The outline: 30 chapters, 6 parts
Tags: NEED (needed to run Memento), ENGINEER (a junior should know it). Device: phone = reading + in-page sandboxes;
MAC = Terminal or the real tools.

### Part 1. The picture (no setup)
1. **The machine does exactly what you say.** NEED. Literal execution; the agent guesses, the machine obeys. First
   program from a blank box. Memento: the guard that stops one hold counting twice (`HoldToComplete.tsx`).
2. **One hold of Done, end to end.** NEED. The map: screen, command, saved on the phone, upload, Postgres, the reminder
   engine, back to the screen. Every stop is a real file.
3. **How we got here, and what is true about AI coding in 2026.** ENGINEER. v1's chapters 3 and 4 in one sitting:
   everything under Memento is old, only the typist is new; the five habits. Dated tables move to a rabbit hole.

### Part 2. Reading and writing code (phone works for all of it)
4. **Values, names, types.** NEED. Strings, numbers, booleans, null, arrays, objects, and the type written next to
   each. Memento: `storage/frozenDefaults.json` and a `type` from `storage/mementoState.d.ts`.
5. **Functions.** NEED. Inputs, outputs, guard clauses, typed signatures. Memento: `tickGap(t: number): number`,
   `whatsnew/model.ts`, `home/greeting.ts`.
6. **Decisions and loops.** NEED. if/else, `===`, truthy and falsy (all of them), for loops, array methods.
   Memento: `tickSchedule()`, the reminder filter in `notifications/v3Reminders.ts`.
7. **Objects, references and copies.** NEED. Two names, one object; spread; JSON. Memento: `clarityCommit.ts` reduces a
   fresh copy so a failed save cannot leave half an edit.
8. **Types as contracts.** NEED. Unions, optional fields, the compiler's red lines, reading a real error, and `as` and
   `!` as ways to lie to the compiler. Memento: `closeSound.ts`, `pagesOverHome.ts`, `moriCommands.ts`.
9. **Errors: throwing, catching, and results.** NEED. try/catch, throw, returning `{ status: 'failed', code }`.
   Memento: `closeDay` throws `action-day-changed`; `clarityCommit` returns its failures instead.
10. **Waiting: async, promises, the event loop.** NEED. `await` pauses one function, not the app. Timeouts and aborts.
    Memento: `syncController` pulls, then pushes; `nativeSyncClient` gives up after a deadline.
    Checkpoint 1: trace a 15-line function by hand, write one from blank, explain one type.

### Part 3. The tools (Mac)
11. **Files, the terminal, and reading live code safely.** NEED. Paths, commands, exit codes, `git show` and
    `git grep` on a pinned commit, and GitHub links on the phone. Specimen: `scripts/publish-update.sh`.
12. **Git 1: snapshots and diffs.** NEED. A commit is a snapshot; read one real Memento diff line by line
    (the MonthCalendar fix, `c588f231a`). Practice in git-lab.
13. **Git 2: branches, merges, and how a change reaches phones.** NEED. Lane branch, review rounds pinned to a commit,
    merge into the test branch, publish an update. Conflicts in git-lab. Recovery basics.

### Part 4. The app, one stop of the Done map per chapter
14. **Screens are functions: components and props.** NEED. View, Text, Pressable, styles, JSX. Memento: `ui/Pressable.tsx`,
    `home/CompletionWash.tsx`. Optional Mac lab: see a screen in the simulator.
15. **State and effects: hooks.** NEED. useState, useEffect, cleanup, refs, and why the hold uses refs. The UI thread
    and the JS thread. Memento: `ui/coveredAfter.ts`, `HoldToComplete.tsx`.
16. **One store, one write gate.** NEED. Commands, reducers, subscribe and publish. Memento: the `commit` gate in
    `rootRuntime.ts`, `case 'closeDay'`, and `home/expansiveHome.ts` as the store in miniature.
17. **Saving on the phone.** NEED. MMKV, the journal's two copies, write then read back, validation.
18. **Talking to servers.** NEED. HTTP, URLs, verbs, headers, JSON, status codes, fetch. Memento: `nativeSyncClient.ts`,
    `ai/transport.ts`. Write a fetch against Memento Jr's server.
19. **Sync: two phones, one account.** NEED. Revisions, merge rules, why the upload waits 4 seconds, why Postgres refuses
    a stale copy. Memento: `syncController.ts`, `sync_user_state`.
20. **Backends: Edge Functions.** NEED. Routes, handlers, Deno, secrets, the AI proxy, the crisis check, rate limits
    that fail closed. Memento: `ai-proxy`, `action-ai-proxy`.
21. **Databases and the trust boundary.** NEED. Tables, SQL, migrations, Row Level Security, and Memento's one policy.
    Real SQL in the page. Memento: the feedback table round trip.
22. **Who you are and what you may do: auth and money.** NEED. Sessions, tokens, the anon key, paid checks done on the
    server, Apple purchases. Memento: `auth/sessionController.ts`, the paid check in the write gate, `billing_entitlements`.
23. **Things that happen while the app is closed.** ENGINEER. Pushes, the 30-minute sender, local reminders, widgets,
    and where Swift and Kotlin come in. Memento: `push-tick`, `notif-engine-v2.ts`, `widgetSync.ts`.
24. **Shipping: builds, over-the-air updates, and rollback.** NEED. Build vs run, fingerprints, what an update can and
    cannot change, functions deployed by hand, rollback per layer. Memento: `publish-update.sh`, `ota-contract.json`.

### Part 5. Engineering habits
25. **Debugging.** NEED. Reproduce, isolate, read the stack trace, Sentry, Metro errors, function logs. Planted bugs.
26. **Testing.** NEED. Read a Memento jest test, write three assertions, run one file, make it fail on purpose.
27. **Security and speed on a phone.** NEED. Trust boundaries, what `EXPO_PUBLIC_` leaks, secure store vs MMKV;
    frames, freezes, `perf/lagWatch.ts`.
28. **Architecture and debt.** ENGINEER. Coupling, cohesion, "where should this live", Memento's real specimens.

### Part 6. Working with agents, and graduation
29. **Supervising agents.** NEED. The ask, the plan, the diff, the claim, duplicates, scope creep, recovery, review
    rounds. (v1's 27 and 28 in one, with native examples.)
30. **Graduation: one real change.** NEED. On Malik's word at the time: a worktree, a branch, one change from a menu of
    small native changes that each come with a test, the review, and the Done journey from memory.

## Memento Jr in 2.0 (recommendation)
Keep Memento Jr v1 (plain JS, in the page) for Part 2. Build Memento Jr 2 for Parts 4 and 5 in the same shapes as the
real app, small enough to read in one sitting: a typed store with one `commit` gate, a `closeDay` command and reducer, a
journal that writes two copies, a sync with revisions, a Deno-shaped server, and the hold button as a component.
Wire in v1's orphaned break-it folders (11, 14, 18) where they still fit.

## Decisions taken without asking (say if any is wrong)
- No swearing in 2.0. v1 allowed it; the current house style is plain and calm.
- Drafts live in `v2/` until Malik reacts, so v1 keeps working. After his yes, 2.0 replaces v1 in `chapters/` and the
  chapter list, and the glossary's chapter numbers are remapped.
- Audio: a rewritten chapter's old narration no longer matches its text, so its audio is switched off until the text is
  final. Regenerating it needs the OpenAI key v1 used (`tools/audiobook_generate.py`); that is one step at the very end.
- Running the app from source (Mac lab) uses one shared library folder (a link, never a copy), per the disk rules.

## Open questions for Malik (recommendations included, none blocking)
1. Chapter length: 35 to 45 minutes. Recommended. Shorter sittings get finished.
2. Order: TypeScript and React early (as above). Recommended. The alternative keeps v1's JS-first order.
3. Exercises: 3 to 5 checked "write it" boxes per chapter. Recommended. Fewer means more reading, less coding.
