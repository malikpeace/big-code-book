# Memento, end to end (the 2.0 teaching map)

Pinned to `origin/fable/u18-ota1` at `f5cbb505e` (test update 105, app 1.1), surveyed 2026-12-03. Read-only: every path and
line below came from `git show` / `git grep` / `git ls-tree` on that sha. Line numbers are true at the pin and will drift;
the symbol names (in backticks) are how you find them again: `git grep -n '<symbol>' f5cbb505e -- memento-native/src`.

Survey method: five read-only passes (three reviews of v1, an app map, a server map), then the Done trace (section 3) was
re-read line by line by Consistency. Lines marked UNCONFIRMED could not be proven from this ref.

Permalink form for the book: `https://github.com/malikpeace/memento/blob/f5cbb505ec74b1130443dc4715910023cdd5672e/<path>#L<a>-L<b>`

---

## 0. The whole thing on one screen

| Part | Where | Language | Size at the pin |
|---|---|---|---|
| The app (iPhone + Android) | `memento-native/src` | TypeScript, TSX, some JS | 636 .ts files (84,376 lines), 368 .tsx (73,991), 46 .js (9,378) |
| The app's tests | `memento-native/__tests__` | TS, TSX, JS | 1,069 test files (165,395 lines), plus 8 under src |
| The server | `supabase/functions` | TypeScript on Deno | 41 functions + `_shared`, 116 .ts files (18,707 lines) |
| The database | `supabase/migrations` | SQL (Postgres) | 88 migrations (10,434 lines), 55 tables |
| iPhone-only native code | `memento-native/targets`, `modules/*/ios` | Swift | 7,576 lines |
| Android-only native code | `memento-native/modules/*/android` | Kotlin | 7,227 lines |
| The old web app | `memento-app/` | plain JS | frozen since 2026-09-11 (v1378). Not the product. History only. |

Stack: React Native 0.86.3, Expo 57, React 19.2.3, expo-router, react-native-mmkv, react-native-reanimated, Supabase
(Postgres + Edge Functions), Sentry (crashes), PostHog (analytics), EAS Update (over-the-air updates).

What is NOT on this ref (it matters for the book's honesty rule): the source of `coach-ai-proxy`, `moon-ai-proxy`,
`coach-sync`, `account-media`, `proof-photos`, `live-activity`, `live-activity-end` and `team` lives on
`origin/fable/coach-v2-founder`, even though the app on this ref calls them (`src/ai/transport.ts:75`, `:82`,
`src/coach/coachSyncNet.ts:8`, `src/profile/pictureNet.ts:8`, `src/proof/proofNet.ts:5`, `src/widgets/liveEndPush.ts:62`,
`src/net/nativeTeamClient.ts:43`). The migration `20261117160000_keep_safety_facts.sql` that `src/sync/syncController.ts:15`
cites is on `origin/fable/safety-facts-server`. So "the server" in the book = the functions on this ref, and any chapter
that teaches the coach server must pin a second sha and say so.

---

## 1. The app, folder by folder

`memento-native/src` has 45 folders. Plain-English name, then the files worth opening (line counts at the pin).

| Folder | What a user would call it | Key files |
|---|---|---|
| `app` | the routes (barely used) | `_layout.tsx` 74, `index.tsx` 244, `+native-intent.tsx` 5 |
| `runtime` | the app's brain: the store, the hosts that pick the screen, command reducers | `rootRuntime.ts` 1607, `LandingAccountHost.tsx` 1526, `productionRoot.ts` 399, `actionAccount.ts` 1150 |
| `home` | the Home screen | `HomeScreen.tsx` 2107, `HoldToComplete.tsx` 177, `DayCard.tsx` 518, `CompletionWash.tsx` 49 |
| `action` | Action, the daily plan | `DayScreen.tsx` 1091, `actionFlow.ts` 699 (a pure reducer), `plan.ts` 307 |
| `storage` | saving on the phone | `journal.ts` 163, `mmkv.ts`, `stateValidation.ts` 244, `frozenDefaults.json`, `normalizeStartup.js` 679 |
| `sync` | cloud sync | `syncController.ts` 276, `transport.ts` 55, `mergeRules.js` 863 |
| `net` | one small HTTP client per server endpoint | `nativeHttp.ts` 66, `nativeSyncClient.ts` 52 |
| `ui` | shared building blocks | `theme.ts` 57, `Pressable.tsx` 15, `haptics.ts` 74 |
| `clarity` | the Clarity interview (finds the Neutron Star, the main goal) | `clarityFlow.ts` 1373, `ClarityExperience.tsx` 637 |
| `memento` | the Memento card, Your Memento | `YourMemento.tsx` 1212, `MementoView.tsx` 476 |
| `moons` | Moons, up to two side goals | `setup/MoonSetup.tsx` 704, `moonStore.js` 471 |
| `ai` | prompts and the transport to the AI proxies | `transport.ts` 261, `actionBrain.js` 1720 (extracted from the web app) |
| `coach` | the AI coach chat | `CoachRoom.tsx` 729, `coachAI.ts` 868, `coachStore.ts` 643 |
| `consistency` | the Consistency page, the fire | `model.ts` 287, `fire/FirePage.tsx` 423 |
| `rewards` | the daily green page, milestones, finale | `DailyReward.tsx` 303, `FinaleCeremony.tsx` 785 |
| `notifications` | reminders, local and push | `nativeNotifications.ts` 684, `v3Reminders.ts` 333, `v3LocalReminders.ts` 309 |
| `widgets` | Home Screen widgets, Live Activities | `widgetSync.ts` 378, `widgetSnapshot.ts` 209 |
| `billing`, `paywall` | purchases, access checks, the paywall | `accessController.ts` 130, `appleCheckout.ts` 164, `PaywallScreen.tsx` 794 |
| `auth`, `entry` | sign-in, sessions, splash | `sessionController.ts` 216, `sessionVault.ts` 47, `AuthScreen.tsx` 293 |
| `update` | the forced "Update Memento" screen, urgent updates | `updateDecision.ts` 49, `urgentUpdate.ts` 212 |
| `perf` | lag measurement | `lagWatch.ts` 72, `lagStats.ts` 237 |
| others | calendar 65 files, mori 29, team 28 (off in 1.1), skins 25, proof 25, blocking 23 (Screen Time), syncbox 19, onboarding 14, rules 12, tour 11, pwupgrade 11, landing 11, entry 9, notes 8, counter 6, checklist 6, protocol 5, zoom 4, star 4, search 4, whatsnew 3, sample 2 | |

### Boot (what runs first)
1. `package.json` `"main": "expo-router/entry"` loads `src/app/_layout.tsx`.
2. `_layout.tsx:1` imports `../runtime/launchBoot` first, for its side effect (the crash-loop marker for safe mode).
3. Top-level calls in `_layout.tsx:25-30`: `startCrashReporting()`, `startAnalytics()`, `startLagWatch()`, `startCardSweep()`, `launchState()`.
4. `RootLayout` (`:46`) renders `GestureHandlerRootView > EdgeBackLayer > <Stack>` plus `<UpdateGate />` (`:66-71`).
5. The one route is `src/app/index.tsx`. In a release build `Index()` (`:225`) ends in `<EntryGate open={openProduction} ...>` (`:243`).
   Lines 226-242 are about seventeen dev-only sample branches: a trap for anyone reading top-down.
6. `openProduction` (`index.tsx:215`) opens the MMKV stores and calls `createRootRuntime` (`runtime/rootRuntime.ts:178`).
7. `EntryGate` restores the session, syncs once, then renders Home through `ClarityAccountHost` > `LandingAccountHost` > `HomeScreen`.

### Navigation
expo-router is nearly unused: one `<Stack>`, one route, and `+native-intent.tsx` rewrites every deep link to `/`. There are
no `router.push` calls in src. Screens switch through React state inside "hosts" (EntryGate, ClarityAccountHost,
landingController's `stage.kind`, and the `Door` union in `runtime/doorsController.ts:14`). Teach this as Memento's choice,
not as how expo-router apps usually work.

### State (one store, one write gate)
- The store: `rootRuntime.ts:243` `let view: RootView`. The signed-in account is `view.session.hydration.state`, a JSON
  object whose 41 top-level keys start from `storage/frozenDefaults.json` (profile, clarity, action, dayRecords, meta,
  prefs, proofEvents, rewards, ...).
- Reading: `runtime.snapshot()` and `runtime.subscribe(fn)`; hosts copy the snapshot into React state.
- Writing: exactly one path, `runtime.clarityHandle().commit(command)` (`rootRuntime.ts:1181`). A typed command goes to its
  reducer (the dispatch at `:1200-1214`), the journal saves it, the view is replaced and `publish()` tells every listener.

### Saving on the phone
MMKV (`react-native-mmkv`), a fast key-value store. `storage/journal.ts` keeps two copies of the account under
`memento.journal.<owner>.primary` and `.pending`, writes each and reads each back (`:150-153`). `runtime/clarityCommit.ts`
wraps it: read, reduce a fresh copy, validate, skip if unchanged, mark "pending upload", save (`:29-54`).

---

## 2. The server, by job

| Job | Functions (lines) | Called from the app |
|---|---|---|
| AI | `ai-proxy` 433 ("the ONLY place its Anthropic key lives"), `clarity-ai-proxy` 7 (re-exports ai-proxy), `action-ai-proxy` 548 (paid), `action-plan-runner` 120 (server job) | `src/ai/transport.ts:131` picks clarity- or action-ai-proxy |
| Sync | none: the app posts straight to Postgres, `POST /rest/v1/rpc/sync_user_state` | `src/net/nativeSyncClient.ts:46` |
| Push and reminders | `push-tick` 1103 (the 30-minute sender), `native-push` 145 (registration only, never sends), `native-notification-goal` 69 (uploads the goal and day facts) | `src/net/nativePushClient.ts`, `nativeNotificationGoalClient.ts:59` |
| Billing | `polar-production-*` (web checkout), `native-apple-purchase` 94, `apple-server-notifications` 46 | `src/billing/accessVerifier.ts:19`, `src/net/nativeApplePurchaseClient.ts` |
| Accounts | `delete-account` 608 | `src/net/nativeDeletionClient.ts` |
| Small helpers | `memento-counter` 95 ("showed up today"), `ics-proxy` 105 (calendar feeds), `memento-stats` 75, `submit-feedback` 82, `submit-report` 123, `redeem-beta-code` 48 | each has one `src/net` or feature caller |
| Ops and beta | `memento-health-monitor`, `memento-public-health`, `sentry-sync`, `testflight-sync`, `report-sweep`, `beta-*` | schedulers and GitHub workflows, not the app |
| Web-app only (frozen) | `record-action-completion`, `locked-in-guarantee`, `report-client-error`, `report-event`, `share-card`, `polar-access`/`checkout`/`portal`/`webhook` | `memento-app/js/*` |

`_shared` (76 files) holds the shared parts: `rate-limit.ts`, `request-security.ts` (CORS, body limits), `crisis-check.ts`
(the safety check before any model call), `ai-budget.ts` (the spend meter), `notif-engine-v2.ts`, `apns.ts`/`fcm.ts`
(Apple and Google push), `billing-service.ts` ("the one entitlement row"), `day-state.ts` (generated from the app's
`src/rules/dayState.ts` so phone and server judge a day the same way).

### The database
- 88 migrations, `20260724113000_safe_user_state_sync.sql` to `20261031130000_beta_ai_cost.sql`. 55 tables.
- `user_state`: one row per account, the whole app state as JSON plus `revision`, `device`, `updated_at`. Its `create table`
  is not in the repo (the first migration already `alter`s it). UNCONFIRMED where it was created.
- Row Level Security is on for every table, and the repo has exactly ONE policy:
  `20260724146000_least_privilege_boundaries.sql:12-15`, "Users can read own state". The same file revokes everything
  from the app's roles and grants back only `select` on `user_state` and `execute` on `sync_user_state`. In plain words:
  the phone may read its own row and call one save function. Everything else goes through an Edge Function.
- Best beginner migration: `20260819120000_feedback_inbox.sql` (15 lines), with its round trip
  `submit-feedback/index.ts` and `src/profile/feedbackTransport.ts:60`.

### How code ships
- Tests: `npm test` (jest, preset jest-expo) and `npm run test:android` (same suite as Android). `npm run check` = typecheck + tests.
- CI (`.github/workflows`, 7 files): `native-ci.yml` runs on main, beta-1 and fable/b958 pushes only, not on ota1.
  No workflow deploys Edge Functions or migrations; server deploys are run by hand.
- Over-the-air updates: `memento-native/scripts/publish-update.sh` (166 lines). `app.json` sets
  `"runtimeVersion": {"policy": "fingerprint"}`: a hash of everything native. An update carries only JS and images, so it
  may only reach a binary with the same fingerprint; `scripts/ota-contract.json` lists the approved binaries.
- Store builds: no `eas.json`; builds are made locally by `.release/build-<n>.sh` (not in git).

---

## 3. THE SPINE: one hold of Done, end to end

Verified line by line at the pin. All paths under `memento-native/src` unless they start with `supabase/`.

| # | Where | What happens | Proof |
|---|---|---|---|
| 1 | `home/HoldToComplete.tsx` | Finger down calls `begin`. A guard refuses a second hold. A 3-second fill starts on the UI thread; a light haptic ticks. | `:143` `onPressIn={begin}`; `:116` `if (finished.current \|\| holding.current \|\| props.completed) return;`; `:25` `HOLD_MS = 3000`; `:123` `withTiming(1, { duration: HOLD_MS ... }, done => { if (done) runOnJS(finish)(); })` |
| 1b | same | Let go early: `reset` cancels, a soft thud, the fill runs back. | `:144`, `:128-136` |
| 2 | same | The fill lands: `finish` fires the success haptic and asks the host. | `:100-112`, `:104` `successHaptic()`, `:108` `onComplete.current()` |
| 3 | `home/HomeScreen.tsx` | The box asks the host to save first, and only flips to its done face if the save worked. | `:741-751` `const r = ... props.onComplete?.()`; `:746` `if (r === false) { refused(p, f); ...}`; `:750` `setOver(...)` |
| 4 | `runtime/LandingAccountHost.tsx` | `onComplete={homeHold}` (`:1269`). `homeHold` is `flipLanded` (`:1160`). It builds the day's record and runs the save with the `done` sound already playing. | `:1125-1139`; `:1138` `soundedSave(soundHandle, !hadProof, () => act({ type: 'closeDay', record, ack: 0 }))` |
| 5 | `runtime/closeSound.ts` | Sound starts with the tap; a refused save swaps it for `error`. | `:12-16` |
| 6 | `LandingAccountHost.tsx:1097` | `act` sends a typed command through the one write gate. | `p.runtime.clarityHandle().commit({ type: 'actionCommand', starHash, day, intent })` |
| 7 | `runtime/rootRuntime.ts` | The gate refuses unless the person is paid and the goal and day still match; then picks the reducer. | `:1186-1189`; `:1202` `reduceActionCommand(...)`; `:1224` `clarity.commit(...)` |
| 8 | `runtime/actionAccount.ts` | `case 'closeDay'`: writes today's record, a completion history row, a proof event (deduped), and updates the streak. | `:822-852`; `:824` throws `action-day-changed`; `:839` `records[day!] = ...`; `:849` `type: 'action-complete'`; `:851` `streak(state, ctx.now)` |
| 9 | `runtime/clarityCommit.ts` + `storage/journal.ts` | Saved on the phone before the hold returns: reduce a copy, validate, mark pending upload, write two copies to MMKV and read each back. | `clarityCommit.ts:29-54`; `journal.ts:150-153` |
| 10 | `rootRuntime.ts:1238-1243` | The store replaces its view, tells every listener (`publish()`), and arms the upload timer. | `:1242` `publish()`; `:1243` `if (changed) autoSoon(...)` |
| 11 | `runtime/productionRoot.ts:183` | The upload waits 4 seconds after the last save (each save restarts the timer). | `AUTO_SYNC = { firstMs: 2000, debounceMs: 4000, retryMs: 15000, maxRetryMs: 300000 }`; timer at `rootRuntime.ts:521-527` |
| 12 | `sync/syncController.ts` | Pull the cloud copy, merge, then push the whole account with the revision it expects. | `:177` pull; `:183` `expected = remote?.revision ?? 0`; `:196` `transport.push(pushing, expected)` |
| 13 | `sync/transport.ts:45`, `net/nativeSyncClient.ts:46` | The request: `POST /rest/v1/rpc/sync_user_state` with the bearer token. | `client.rpc('sync_user_state', { p_state, p_device, p_expected_revision })` |
| 14 | `supabase/migrations/20261010120000_user_state_size_bound.sql` (the latest definition) | Postgres refuses a stale revision (`:94-103`), an oversized state (`:107-117`) or a blank copy over real work (`:119-129`), else saves and bumps the revision (`:131-138`). A trigger keeps a recovery snapshot first. | `reason := 'stale_revision'`; `revision = us.revision + 1` |
| 15 | `rootRuntime.ts:507-509` | After a confirmed sync, if reminders are on, the goal and day facts go up. | `void service.uploadGoal?.(controller.signal)` > `native-notification-goal` |
| 16 | `supabase/functions/push-tick` + `_shared/notif-engine-v2.ts` | Separately, every 30 minutes, the sender decides one notification per user per day. A kept day gets no reminder (at most a weekly note), and the next morning may bring a milestone message. | `push-tick/index.ts:1-3`; `:1079-1081` refuses calls without the cron secret; `notif-engine-v2.ts:173-177`, `:183-188` |
| 17 | `notifications/v3Reminders.ts:289`, `widgets/widgetSync.ts` | On the phone, today's local reminders drop out once the day is closed; widgets redraw within about 400 ms. | `const open = (d) => due(d) && !(d === x.today && x.closedToday) && ...` |
| 18 | `LandingAccountHost.tsx` | Back on screen: after `FLIP_LANDS_MS = 1000` (`:124`), `landReward` (`:769`) plays the green `CompletionWash` (`:1406`) and then the daily `RewardLayer` (`:1492`). | |

What Done does NOT do: it never sends a push by itself (`native-push/index.ts:1` "never sends a notification",
`native-notification-goal/index.ts:1` "No send"), and it never calls `record-action-completion` (web app only).
Also sent: a PostHog `box_confirmed` analytics event (`runtime/analytics.ts:297`).

UNCONFIRMED: where the production 30-minute cron for push-tick is scheduled (not in any migration;
`native-notification-goal/index.ts:2` says "no production or cron activation implied"). Which of the three Home hold
mounts a given person sees (`syncbox/FaceView.tsx:246`, `HomeScreen.tsx:1504`, `HomeScreen.tsx:967`) depends on
`boxes?.faces.a`; all three end at the same `onComplete`.

The one-paragraph version for chapter 2: the hold is drawn by `HoldToComplete`; after 3 seconds it asks Home, Home asks the
account host, the host sends one `closeDay` command through the app's single write gate, the reducer writes today's record,
the journal saves it on the phone twice and reads it back, the screen flips and plays the green page, and about 4 seconds
later the whole account is uploaded to Postgres, which accepts it only if nobody else saved in between. Reminders are
decided later, on the server's own clock.

---

## 4. Teaching specimens

Small files that show one idea each (paths under `memento-native/`):

| File | Lines | Idea |
|---|---|---|
| `src/whatsnew/model.ts` | 11 | a string-literal union and one decision function with a guard clause |
| `src/home/greeting.ts` | 36 | pure functions, `as const`, modulo, try/catch with a fallback |
| `src/update/updateDecision.ts` + `__tests__/update-decision.test.ts` | 49 + 122 | small pure functions next to their tests |
| `src/runtime/closeSound.ts` | 17 | a generic with a constraint, a function passed as an argument; on the Done path |
| `src/runtime/pagesOverHome.ts` | 18 | a union type, an object type, boolean helpers |
| `src/runtime/moriCommands.ts` | 50 | a discriminated union and a reducer that throws on bad input |
| `src/ui/Pressable.tsx` | 15 | wrapping a component, rest/spread props |
| `src/ui/coveredAfter.ts` | 16 | a custom hook: useState, useEffect, cleanup |
| `src/home/expansiveHome.ts` | 55 | a tiny external store with listeners: the root runtime in miniature |
| `src/home/CompletionWash.tsx` | 49 | a typed component with an animation |
| `src/sync/transport.ts`, `src/net/nativeSyncClient.ts` | 55, 52 | interfaces, async/await, throwing, timeouts |
| `src/runtime/clarityCommit.ts` + `__tests__/clarity-commit.test.ts` | 99 + 88 | a result union, closures, try/catch/finally, a fake disk in tests |
| `supabase/migrations/20260819120000_feedback_inbox.sql` | 15 | a table, RLS on, no policies |

Debt specimens (state them as facts, not insults): `src/home/HomeScreen.tsx` (2,107 lines, 27 useState, 50 useEffect),
`src/runtime/LandingAccountHost.tsx` (1,526 lines, one component from line 240 to the end), `src/runtime/rootRuntime.ts`
(1,607 lines, a 14-branch nested ternary for dispatch), `src/runtime/actionAccount.ts` (one switch with 63 cases),
`src/ai/actionBrain.js` (1,720 lines of untyped JS extracted from the web app).

## 5. Counts teach badly
v1 printed counts ("33 migrations", "43 test files", "38 files") that were wrong within weeks. 2.0 teaches the command
that produces the number, then shows its value at the pin:

```sh
git -C ~/Downloads/MEMENTO ls-tree -r --name-only f5cbb505e supabase/migrations | wc -l      # 88
git -C ~/Downloads/MEMENTO ls-tree -r --name-only f5cbb505e memento-native/__tests__ | grep -c '\.test\.'   # 1,069
```
