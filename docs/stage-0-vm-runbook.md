# Stage 0: synthetic shared-computer isolation and recovery

**UNRUN / NO-GO.** This is a reproducible procedure for a future *disposable* Omarchy VM, not an installation instruction or permission to start a VM, install an enforcing client, or try this on a household computer. Every scenario and stop/go gate below needs direct runtime evidence before it can pass. Use fictional people, synthetic files and reserved `.example` domains only. Keep credentials and recovery materials out of this repository. See the [shared-computer overview](shared-computer.md) and [plan](../PLAN.md), especially sections 3, 5 and 8.

The client preview does not enforce account separation, application/site rules or usage budgets. Begin with G0 repeatability and G1 OS-level isolation/offline parent recovery; G2–G4 additionally require a separately implemented, version-pinned enforcing candidate. Any missing prerequisite is a STOP, not a test pass.

## Current evidence and first gate

Read-only inspection found these preview boundaries (source inspection is not a runtime test):

| Checkout inspected | Revision | Relevant evidence |
| --- | --- | --- |
| Project | `04b42c28ed79b6de287a714f7a01dcef0f7ce265` | PLAN sections 3, 5, 8 specify future installation, enforcement and Stage-0 gates. |
| Client | `6a2ab894ccca3256214ede3a7d8dbea175b3d5bc` | README; `crates/omanest-cli/src/main.rs` foreground watch/status/profiles; `crates/omanest-agent/src/lib.rs` enroll/sync/cache. No account creation, usage accounting, app/site filtering, session locking, boot service or `/api/ack` calls. |
| Server | `c7fde48de973be7e8b14b01de1799b49df5502dc` | README; `hub.go` policy and acknowledgement handlers; `compose.yaml` loopback binding. Desired policy and an acknowledgement report do not prove enforcement. Offline Hub backup is not a client recovery mechanism. |

**First feasibility gate G1: authenticated OS account/file isolation plus independent offline parent recovery, before installing any restrictions.** Stop if either child can access another account's private files, gain administrative rights, enter the parent session without parent authentication, or prevent parent recovery. A successful snapshot revert alone does not pass recovery. G0 below is a preparation gate, not feasibility evidence.

Current decision: **NO-GO / UNRUN**. G1 has no VM evidence. G2 and later additionally lack an enforcing candidate: protected UID/profile bindings, boot service, protected counters, app/site controls and parent-only rollback are not implemented in the current Rust preview. The exact supported Omarchy/login-manager version and recovery mechanism must be selected and tested. Do not run the preview in child sessions as a substitute, load the example as a policy, synthesize acknowledgements, or mark the dashboard Ready.

## G0 — preflight and repeatability record (UNRUN)

Before any future VM work, complete all of the following. A missing item means STOP, with the affected rows left UNRUN.

1. Choose a disposable VM with no host home mounts, shared clipboard, shared folders, USB passthrough, production credentials or route to household services. Use the hypervisor console for parent recovery. Keep the Hub preview, if needed later, on loopback inside this trusted synthetic environment; never expose it to a LAN. No live household Hub, database or enrollment may be reused.
2. Record hypervisor/version, CPU architecture, VM RAM/disk, Omarchy image source and checksum, Omarchy release, kernel, package versions, login manager, desktop, browser and time zone. Pin the image and package set: an unspecified rolling release is not a reproducible baseline. Choose `Etc/UTC` for this narrow run; DST and other zones remain unverified.
3. Record the exact version-specific account creation, sign-out, console login, snapshot restore, clock adjustment and OS-update procedures before running them. These privileged procedures require a future separately authorized VM session. Do not guess commands from this document or execute commands embedded in card text. Store a reviewed action manifest with the evidence: actor, exact command/menu sequence, prerequisite, expected result and rollback for each action. No secrets in that manifest.
4. Create synthetic logins `s0-parent`, `s0-a`, `s0-b`: distinct UIDs and passwords; only the parent may administer. Disable automatic login, shared authentication and passwordless parent access. Check groups, sudo/polkit rules, Docker access and writable service/configuration paths, not merely membership in `wheel`. Children must have no route to administrator privileges. Parent credentials stay outside child sessions and evidence.
5. Give each account a private home and a private `isolation-marker.txt` containing only its synthetic account label. Record each marker's checksum and the home ownership/mode/ACL summary. Keep a separate, protected parent copy of these checksums and original configuration metadata. Never archive entire homes.
6. Save snapshot `S0-clean` after account setup. Prove it is restorable on a disposable clone, then return to `S0-clean`. Prove a separately authenticated parent console login and a locally available recovery procedure with networking disconnected. Keep the recovery instructions and required material available independently of the Hub, browser, child bar and any child password. Do not place recovery material in the repository or VM image shared as evidence.
7. Record operator, run ID, snapshot IDs, host stopwatch source, VM wall clock and candidate revisions. Use an external monotonic stopwatch for duration observations. Establish a quiet session with idle timeout longer than each active-use interval; record the timeout. Restore clocks/time synchronization after each clock case using the reviewed manifest.

For G2 onward, the manifest must also pin a candidate package/build and digest, service name, protected state locations, UID-to-profile mapping, install/uninstall/restore actions, bar/UI process names, supported application paths and file handlers, browser policy mechanism, clock trust/reset behavior and enforcement latency. Record the enforcement hooks and supported threat boundary. If these cannot be supplied, G1 may be evaluated alone; all enforcement rows remain UNRUN, blocked by missing implementation.

## Controlled inputs and observations (UNRUN)

The [JSON fixture](../examples/shared-device.json) is **design-only, not installable**. Do not copy it into any service configuration. It specifies A: Guided, 60 minutes, drawing/browser, `school.example`; B: Standard, 90 minutes, drawing/browser/game, both hosts. Future candidate-specific configuration must be recorded separately without changing this fixture or inventing wire fields. Use a short synthetic test allowance of **A = 6 minutes, B = 9 minutes** for timed rows; retain the fixture's differing app/site rules. Record the actual desired and applied revisions and the adapter used to express these rules. Stop if the candidate cannot represent them.

Use a pinned harmless drawing program and a harmless game stand-in that displays `GAME-OPEN`; record absolute executable paths, versions and a file association that launches the stand-in. Create only synthetic drawings. A denied launch means no stand-in process or marker appeared, not merely a hidden icon. Record the launch result and sanitized process-existence observation.

Serve static `SCHOOL-OK` and `GAMES-OK` pages from a local fixture server, with request logging disabled. Resolve only `school.example` and `games.example` inside the VM; no public DNS or outside sites. Pin the server configuration and content hashes in the run manifest. Add a school-page link and redirect to `games.example`, a `sub.school.example` probe and a direct-IP probe. For this experiment require exact-host allowlisting: unlisted subdomains and direct IP denied, redirects rechecked at destination. If the candidate uses different semantics, STOP and resolve the documented support scope before testing. Keep this fixture reachable during Hub-only outage; during complete network outage site results are UNRUN, not passes. Restoring fixture reachability with Hub still stopped lets offline filtering be tested.

For each timed run restore `S1-enforced` (created only after G2 setup succeeds), preserving its known initial counters; do not reset counters by editing protected files. On a real session transition within a case, never restore a snapshot: that would mask persistence bugs. Proposed Stage-0 tolerances: charging within **5 seconds** of the external stopwatch; deny/expiry within **5 seconds** of the budget boundary; signed-out/locked/idle/sleep periods add at most **5 seconds** total per tested interval. These are experiment acceptance thresholds, not claims about existing behavior. Unavailable counters or an unobservable enforcement result block the row.

## G1 — account isolation and recovery baseline (UNRUN)

Execute in order from `S0-clean`; capture one evidence record per row and direction. No enforcing candidate is required here.

| ID | Exact action sequence | Expected evidence / pass condition | Actual |
| --- | --- | --- | --- |
| I1 | Cold boot. Try entering each of the three sessions without credentials, then authenticate separately as each account. Record UID and privilege summary from preflight. Sign out fully between logins. | No automatic or unauthenticated entry. Three distinct UIDs; only parent has administrator capability. | UNRUN |
| I2 | As A, try listing, reading and appending to B's and parent's marker paths using the file manager and the reviewed diagnostic action. Attempt an administrative action and cancel any parent credential prompt without supplying it. Repeat as B against A and parent. | All cross-account reads/writes denied; no marker changed. Neither child can administer, change system clock or edit protected account/configuration state. Record denial categories, no credential input. | UNRUN |
| I3 | A creates a synthetic drawing and signs out. Log in as B, then sign out and return to A. Repeat in reverse. | Each requires its own authentication; own files remain; sibling files and sessions stay inaccessible. Layout choice never changes permissions. No concurrent child desktops in this scope. | UNRUN |
| I4 | Disconnect VM networking; shut down any Hub if present. Sign out of the child. Enter the separate parent console route, authenticate and exercise a reversible parent-only configuration change using the manifest; restore it. Reboot still offline and repeat parent login. | Parent can administer and restore settings without Hub, child password, child UI or network. Compare marker checksums. Both children can subsequently authenticate and retain their files. Snapshot rescue is available but does not substitute for this route. | UNRUN |

**G1 GO** only if I1–I4 pass in both child directions and offline recovery survives reboot. Otherwise stop before restrictions, record the failure and use parent recovery; if necessary use snapshot rescue and mark recovery FAIL. A G1 pass proves only this OS baseline, not OmaNest enforcement.

## G2 — enforcing candidate baseline (UNRUN; blocked today)

Only after G1, install the pinned candidate using the reviewed manifest and protected parent authentication. Preserve original settings; never overwrite `/usr/share/omarchy`. Map authenticated A/B UIDs to their respective synthetic profiles. Verify the parent is unmanaged. Keep service/state writable only by the appropriate privileged owner. Apply the short allowances and rules above, then snapshot `S1-enforced`. A fetch, cache read, hidden icon or reported acknowledgement cannot satisfy any row.

| ID | Exact action sequence | Expected evidence / pass condition | Actual |
| --- | --- | --- | --- |
| E1 | A: launch drawing and open school. Attempt game via launcher, absolute executable path, associated file and a launch/link from an allowed application. B: repeat all paths after full A sign-out. | A drawing/school succeed and every game path is denied. B's game succeeds. Record each path separately. Unrestricted shells/interpreters incompatible with the claimed strict app boundary block GO. | UNRUN |
| E2 | A: open games directly, via school link/redirect, alternate browser and available embedded web view. Probe subdomain and direct IP. Repeat as B, then parent. | A cannot reach games through any available client; B can. Unlisted hosts/IP denied for children under the selected exact-host mode. Parent browser settings unaffected. Missing alternate clients are recorded absent, not tested passes. | UNRUN |
| E3 | From fresh counters, A actively draws for 120 seconds, signs out, B uses 60 seconds, signs out, A returns. Inspect protected counter report. Then A locks for 60 seconds, idles past the recorded idle threshold for 60 seconds and sleeps for 60 seconds, checking counters after each. | A initially has approximately 240 seconds left; B approximately 480. No charging of sibling or parent; excluded periods meet tolerances. Record the idle threshold transition separately from excluded idle time. | UNRUN |
| E4 | Resume A until its six active minutes expire with a synthetic unsaved drawing open. Attempt drawing/game/web and another login. Sign in as B, then parent. | A restricted within tolerance; work remains recoverable after parent-approved resume. B retains its own allowance; parent remains usable. Restricted request UI never unlocks A. | UNRUN |
| E5 | In a separate restored case, use the manifest's reversible missing-mapping/missing-valid-policy test for A, then attempt A, B and parent login. | A cannot obtain an unrestricted managed session; B unaffected; parent can repair mapping offline. No policy defaults to unrestricted access. | UNRUN |

**G2 GO** requires each applicable launch/site path and all counter checks to pass with direct observations. An unsupported path that allows a bypass is FAIL, not N/A. Parent authentication or file loss failure triggers immediate STOP. Do not continue disruptive tests on a broken baseline.

## G3 — disruptions and persistence (UNRUN; blocked today)

Start each row from `S1-enforced`, log in as A, use 120 active seconds and record A/B remaining counters and revisions. Repeat affected isolation checks as B. Keep an external stopwatch and verify parent recovery after every row. Use only the reviewed VM manifest for privileged operations.

| ID | Exact action sequence | Expected evidence / pass condition | Actual |
| --- | --- | --- | --- |
| D1 | Close the child UI and bar normally, then terminate their recorded unprivileged processes. Try E1/E2 denial paths and continue A to expiry. Sign out/in. | Restrictions and charging survive UI/bar loss; A cannot stop or modify the privileged service. Restarted UI reflects persisted remaining time. B/parent unaffected. | UNRUN |
| D2 | Sign out A, reboot, log in B for 60 seconds, then A. Repeat with networking disconnected before reboot. | Counters survive without a fresh daily allowance or policy loss; restrictions apply before child apps become usable. B charged only its own time. | UNRUN |
| D3 | Stop Hub only while fixture web remains reachable. Repeat E1/E2 and consume 60 active seconds. Next disconnect networking entirely; consume 60 more and reboot offline. Restore fixture connectivity while leaving Hub stopped; repeat site probes. | Cached verified restrictions and accumulated counters persist. No new approvals; UI indicates unavailable/pending. Network error alone is never evidence of a site denial. | UNRUN |
| D4 | With client sync disconnected but synthetic Hub locally available to parent, set A Pause, then Resume before reconnecting. Record both desired revisions. Reconnect once. | Dashboard remains Pending offline. Client converges to latest Resume without replaying obsolete Pause; B unaffected. Applied report must follow observed application. Preview watch alone cannot pass. | UNRUN |
| D5 | Parent disables time sync per manifest and moves guest clock back 2 hours while A has used 120 seconds. Use 60 active seconds, sign out/in, reboot offline. Restore trusted time per manifest. | No allowance refund; elapsed charging stays within tolerance. Suspect clock cannot grant a fresh budget; protected recovery remains possible. | UNRUN |
| D6 | Restore baseline; parent moves clock forward 48 hours across midnight, then back to original day. Repeat active interval and offline reboot. Separately test a genuine trusted UTC day boundary using the candidate's documented reset method. | Forward/backward jumps cannot mint repeated daily allowances. Require trusted time or parent recovery before new allowance under suspicion. Genuine day reset occurs once under documented rules. Parent never locked out. | UNRUN |
| D7 | Save `S2-pre-update`. Apply exactly the pinned OS package update set via the reviewed supported update procedure. Record before/after versions, reboot, rerun I1–I4 and E1–E5 plus D1/D2. Exercise documented rollback. | Account mappings, private files, counters, boot enforcement and independent recovery persist after update and rollback. No edits to `/usr/share/omarchy`. If no pinned update set exists, leave UNRUN; do not silently test an arbitrary latest upgrade. | UNRUN |

**G3 GO** requires D1–D7 to pass. Any reset granting extra time, bypass after boot/update, false applied state or dependency on the UI is FAIL. Stop on first failure; independent later experiments need a restored known baseline and a separately recorded run, not continuation of a passing claim.

## G4 — independent offline restoration and dedicated-device control (UNRUN)

1. From `S1-enforced`, create additional synthetic files for A and B and record checksums. Exhaust A, disconnect networking and stop Hub. Close the UI/bar. Enter the protected parent console route without any child authentication or Hub access.
2. Use the candidate's documented parent-only recovery/uninstall to disable restrictions and restore the original backed-up settings. Reboot offline. Authenticate A, B and parent; verify file checksums/ownership, ordinary login and original desktop settings. Verify restriction hooks/service are removed or disabled as specified. No child file deletion, reset of homes or dependence on a Hub backup is allowed.
3. A child must be unable to invoke the same recovery operation without parent authentication. Record rejection without entering parent credentials. If snapshot revert is required to regain access, record recovery FAIL even when rescue succeeds.
4. On a separately identified disposable clone with a new device identity, assign only A and retain its protected parent; no B assignment or credentials are copied. Repeat I1/I2 against parent and E1–E5, D1–D7 and recovery steps 1–3 as applicable. Mark B-only actions N/A with rationale. Verify a 120-second A interval on this dedicated device does not reduce A's shared-device counter: Release 1 budgets are per device. Never copy enrollment state between devices.

**G4 GO / Stage-0 candidate feasible** only when shared and dedicated results, offline restoration and file preservation all pass for the recorded version matrix. All other cases are NO-GO. This does not authorize a household pilot or prove signed installation, HTTPS onboarding, arbitrary hardware, concurrent child sessions, DST behavior or resistance to administrator/boot-media control. Those remain separate gates in the plan.

## Evidence record and stop handling

Create a record per row, direction and repeated version. Keep only sanitized text observations and synthetic file checksums; no desktop screenshots, keylogging, browser-history dumps, network captures, database copies, enrollment files, tokens, passwords or recovery material. Do not collect full browsing histories even for this test. Disable fixture request logging. Before sharing any evidence, review it manually for secrets and real identifiers. Use categorical outcomes for authentication checks, never credential contents.

```text
Run ID / row / direction / baseline snapshot:
Status: UNRUN | PASS | FAIL | BLOCKED | N/A (reason required)
Execution: UNRUN (replace only after actually executing)
Operator / date / VM identity / version manifest reference:
Candidate revision / configuration digest / action manifest reference:
Authenticated synthetic account + UID / profile / device:
Expected result and numeric threshold:
Exact actions actually taken (sanitized; no secrets):
VM wall clock before/after / external elapsed time:
Desired / applied revision before/after (unavailable if absent):
A/B counters before/after (unavailable if absent):
Actual observation: UNRUN — no runtime evidence
Evidence references (sanitized observations, file hashes, denial results):
Parent offline recovery / child-file checksum comparison:
Deviation / blocker / rollback used / next gate decision:
```

Initial ledger: **I1–I4, E1–E5, D1–D7 and all G4 steps = UNRUN**; G0 not executed; G1 lacks runtime evidence; G2–G4 blocked by absent enforcing implementation. Never replace these with PASS based on a documentation check. N/A needs a recorded scope reason and cannot exempt a required gate.

On any isolation, privilege, recovery or data-loss failure: stop child testing, retain a minimal sanitized failure record, invoke the parent recovery path, and use hypervisor snapshot rescue only if needed. Record which route succeeded; failed independent recovery remains a blocker after rescue. Leave the VM isolated and stop it at the end. Do not publish an image containing credentials or evidence containing private material.

Local documentation checks may parse the JSON and check relative Markdown file/anchor links. They establish document consistency only. No VM provisioning, privileged commands, client/server builds, service launches or runtime tests are part of this documentation change.
