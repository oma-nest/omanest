# Fizzy #247 — acceptance matrix and evidence ledger

**HUMAN-REVIEW-ONLY · NO-GO · every runtime row UNRUN.** Follow the
[protocol, consent gates and stop rules](pilot-gate-protocol-247.md). A checkbox,
expected result or evidence placeholder below is not an observation. Historical
Docker results and local document checks are separate evidence classes and cannot
be promoted into these rows. No household pilot is authorized.

## Required matrix — proposed actions and pass criteria

Expand rows marked **both** into `shared/A`, `shared/B` and `laptop/A` records;
repeat parent/sibling checks as stated. Do not combine a laptop pass with a missing
shared result. B exists only on shared; absence on laptop is an explicit scope
check, not a second B login. M06/M07 and the 15-minute request must cover both
computers. Record each launch/navigation vector separately, including absent
clients as absent rather than passed. All thresholds come from the protocol.

| ID / PLAN coverage | Proposed action | Required observed result and evidence | Actual / evidence |
| --- | --- | --- | --- |
| M01 · §§3,5,8 isolation | After C1–C7, authenticate A→B→A on shared with full sign-out; A→parent→A on laptop. Try cross-account marker reads/writes and admin operations in both directions. Test missing/stale mapping and missing valid policy using the reviewed candidate procedure. | Distinct authenticated non-admin child accounts, parent unmanaged; no sibling files/session/admin access. A's missing policy blocks managed use while B/parent remain usable. Record OS identity/privilege summaries, denial categories and preserved marker hashes. | UNRUN / E-M01 absent |
| M02 · §§4,5 time, both | From fresh 6/9-minute counters, A draws for 120 seconds on shared; B for 60 seconds; A returns. Separately draw for 60 seconds on laptop. Lock, idle past threshold, sleep and sign out for measured intervals on both. | Shared A ≈240 seconds left, shared B ≈480, laptop A ≈300 within tolerance; excluded states do not charge beyond tolerance. Parent use charges neither child. Counter and stopwatch records show per-device scope in UI/reports; no pooled allowance. | UNRUN / E-M02 absent |
| M03 · §§4,5 expiry, both | Continue each budget to expiry with a synthetic unsaved drawing. Try reopening apps, signing in and using the restricted request screen; test allowed window, pause and bedtime in separate baseline cases. | Restrict within five seconds, preserve recoverable work, request screen grants no access. Other child/device and parent remain available. Pause/window/bedtime dominate extra time unless explicitly changed. Record work hashes after recovery and actual denial/latency. | UNRUN / E-M03 absent |
| M04 · §5 apps, both | A tries game from launcher, absolute executable path, file association/open-with and allowed app. Check shell/interpreter/helper and replacement paths in the supported threat boundary. B repeats game paths; A draws on both computers. | All A game paths denied, allowed drawing succeeds; B game succeeds; parent unaffected. Observe actual process/marker outcomes, not hidden icons. Unrestricted interpreter or unmediated route is NO-GO for strict apps, not N/A. | UNRUN / E-M04 absent |
| M05 · §5 sites, both | Open school/games directly and through links/redirects, alternate browser and available embedded webview. Probe unlisted subdomain/private fixture address and alternate browser profiles, guest/private modes and supported helper routes. | A school allowed/games denied on both; B games allowed. Exact-host/destination rules hold; parent/sibling browser settings unchanged. Record fixture reachability control plus denial category per vector, no URLs/history dumps. Offline network failure cannot prove filtering. | UNRUN / E-M05 absent |
| M06 · §§3,4,8 phone/LAN | With C3/C6 satisfied, parent authenticates from test phone on approved lab LAN. Change A time/app/site rules, then pause/resume; observe shared and laptop before/after. | Phone shows correct child, both target devices, per-device budgets, desired/applied revisions and Pending until actual application. Controls on both visibly change within 30 seconds; B and parent unchanged. Capture sanitized revision/timing/action records, not credentials. | UNRUN / E-M06 absent |
| M07 · §§3,4,8 phone/VPN | Repeat M06 from isolated test uplink over the approved private VPN. Drop VPN during an edit, restore it and inspect state. Attempt outside approved route with no credentials sent to an untrusted endpoint. | Same actual time/app/site results on both; no LAN-only assumption, public exposure, HTTP fallback or duplicate action. Pending/error during interruption; authenticated convergence after reconnect. Record route identity categorically and version manifest, no traffic capture. | UNRUN / E-M07 absent |
| M08 · §§4,8 request 15 | On restricted shared-A ask for 15 minutes, parent approves exact request/device on phone. Retry submission/decision/receipt; repeat separately on laptop-A. | One 900-second grant per approved target, never two; base daily limit unchanged. B and A's other device unchanged. Request/decision/applied states remain distinct until observed use. Record request scope/ID, revision, expiry, counters and parent decision, no free text. | UNRUN / E-M08 absent |
| M09 · §§4,5 request limits | On both devices test decline, stale decision, expiry boundary, request offline/Hub unavailable, and approval ten minutes before bedtime. | No grant on decline/stale/expired/offline-unapproved request; repeated receipts add nothing. Approved time stops at unchanged bedtime, not 15 minutes later. No fake success or unlocked restricted desktop. Request/grant contract must first be settled; model arithmetic is insufficient. | UNRUN / E-M09 absent |
| M10 · §§5,8 offline/reconcile, both | From fresh baselines, disconnect client sync while parent Hub and fixture web remain reachable. A uses 120 seconds shared and 60 seconds laptop; B uses 60 seconds shared. Keep sessions locked outside measured use. Parent sets A Pause then Resume. Reboot clients offline, restore fixture reachability if needed, then sync and retry usage upload twice, including after another restart. | Cached verified controls hold before/after boot; latest Resume applies without obsolete Pause. Totals shared A 120, laptop A 60, shared B 60 within measurement tolerance; retries/restart add exactly zero to those recorded totals. Per-device counters and dedup IDs/revisions reconcile once. Pending/last-contact stays honest; no forged ACK. Hub model tests alone cannot pass this. | UNRUN / E-M10 absent |
| M11 · §§4,5 UI/Hub failure, both | Stop Hub entirely, close child UI/bar, use cached app/site rules with local fixtures reachable, exhaust time; then make the lab network unavailable. Reboot offline and return; restore only fixture network while Hub remains unavailable. | Privileged controls survive UI loss and reboot; no new allowance or approval. A exhaustion leaves B/parent usable. Site denial is observed with reachable controls before/after total outage; total-outage site probes recorded unobservable, never PASS. Parent console recovery remains independent. | UNRUN / E-M11 absent |
| M12 · §5 time trust, both | Use reviewed disposable-clock procedures for lock/sleep, trusted midnight, DST spring/fall boundaries, backward/forward jumps and reboot. Record external elapsed time and calendar. | No double charge, extra allowance or repeated day reset; household date governs per-device budgets. Suspect time requires trusted recovery or parent intervention before a fresh allowance. Caller-supplied timestamps in #241 do not establish this. | UNRUN / E-M12 absent |
| M13 · §§3,8 enrollment/update | Against isolated candidate only, test expired/mismatched/replayed invitation, revocation, fresh enrollment and rejected stale policy. With an approved pre-existing artifact, exercise pinned update and rollback; rerun isolation/time/app/site/UI/offline checks on both. | Wrong/expired/replayed enrollment denied; unique device scope; revoked identity cannot sync; offline revocation cannot recall cached data. Update/rollback preserves files, counters, bindings and trust restrictions without reviving old authority. Record versions and follow-up row references. No signing/build/install is authorized now. | UNRUN / E-M13 absent |
| M14 · §§3,8 independent rollback, both | Exhaust A, stop Hub, disconnect network, close UI; authenticate via independent parent console. Invoke reviewed recovery/uninstall, reboot offline, compare original settings and all synthetic files. Try recovery as A/B without supplying parent credentials. | Parent-only recovery succeeds within preapproved deadline without Hub, phone, child password or UI. Original settings/login restored, file hashes/ownership preserved, hooks/service removed or disabled as specified. Snapshot-only rescue = FAIL. Old backup trust must never auto-activate. | UNRUN / E-M14 absent |
| M15 · §§3,8 cleanup | Execute protocol cleanup against the exact run inventory after success, failure or cancellation. Review retained evidence and revoked test credentials. | No unintended test service/route/trust/profile remains; baseline restored and verified. All run-owned state accounted for with deletion or protected retention deadline. No unrelated resource removed; pending revocation or unknown residue prevents closure. | UNRUN / E-M15 absent |

No row may be waived merely because the implementation is missing. N/A requires
a reviewer-approved scope reason for a subcase and cannot excuse a required
control on either device. Missing alternate software can be recorded absent, but
an available bypass is FAIL. At initial review, **C1–C7 unresolved; M01–M15 UNRUN;
all enforcement, phone/LAN/VPN, installation and recovery gates blocked**.

## Evidence record template — placeholders only

Create one record per matrix expansion in a future authorized run. `E-Mnn` above
names a required artifact family, not an existing file. No runtime evidence was
created by #247. A real PASS requires an actual observation and human review of
its provenance; filling a template cannot prove a result.

```text
Protocol revision: 1
Run ID / row ID / repetition / device / profile: UNSET
Status: UNRUN (future choices: PASS, FAIL, BLOCKED, N/A with reviewed reason)
Consent C1-C7 / private action manifest reference / reviewer: UNSET
Operator alias / execution date and zone / baseline identity: UNSET
Project, client, Hub revisions / reviewed patch digests: UNSET
OS, architecture, kernel, login manager, browser, service, phone, VPN versions: UNSET
Candidate artifact digest / configuration digest / supported scope: UNSET
Authenticated account UID/incarnation / approved mapping reference: UNSET
Expected behavior / exact threshold / prerequisite row evidence: UNSET
Exact executed commands or menu sequence (sanitized): UNRUN
Desired / fetched / actually applied / reported ACK revisions before and after: UNSET
Counter buckets and units / request scope, ID, expiry / upload IDs: UNSET
External elapsed time / trusted wall time / timezone / connectivity: UNSET
Actual outcome, including negative and reachability controls: UNRUN
Sanitized artifact path + SHA256 / collection method / reviewer verification: ABSENT
Sibling and parent checks / file hash comparison / recovery elapsed time: UNRUN
Deviation / stop cause / rollback or rescue / residual state: UNSET
Evidence owner / retention deadline / cleanup result: UNSET
Gate decision: NO-GO
```

Permitted artifacts are short manually sanitized text observations, version and
command manifests, synthetic marker hashes, numeric totals and categorical denial
outcomes. Store credentials/recovery material separately and never attach them.
No keylogging, desktop screenshots of activity, full browsing history, packet
captures, databases, enrollment bundles or home-directory archives. Review text
before sharing; even fictional credentials must not enter the repository.

## #247 local checks and artifact commands

This documentation change adds no executable protocol model or schema validator:
duplicating a fixed checklist would not validate consent or evidence. Therefore
there is no new test implementation or RED/GREEN claim. Review completeness by
checking C1–C7, all M01–M15 expansions and the required evidence fields. Any later
validator must first demonstrate a failing test and remain explicitly incapable
of certifying live enforcement.

Commands below are safe repository checks, **not pilot commands**. From the project
root, the selected Stage-0 unit classes avoid the relay tests, which open sockets.
They run local subprocess/tempfile and static-fixture assertions only. They do not
start Docker or access its socket. No dependency installation or network is needed.

```sh
python3 -m json.tool examples/shared-device.json >/dev/null
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests/stage0-docker python3 -m unittest -v test_scenario.ScenarioTests test_harness.RunnerTests test_harness.TopologyTests
git diff --check
git diff --exit-code -- PLAN.md examples/shared-device.json tests/stage0-docker
git status --short
```

To capture future **sanitized text artifacts only**, record the exact command/menu
sequence, exit code and output summary per row; hash a reviewed artifact locally
with `shasum -a 256 /path/to/sanitized-artifact.txt`. This placeholder command is
UNRUN and grants no access to a target or credential file. Runtime commands must
come from the reviewed version-specific action manifest, not invented shell
recipes in this document.

Historical Stage-0 build/run instructions remain in its README; they require network/build
resources and are **not run here**. Full relay tests, Docker/Compose runtime,
client/server builds/tests, Omarchy/GUI enforcement, phone/LAN/VPN, installation,
signing, household use and production recovery all remain **UNRUN in #247**.

### Local validation receipt — 2026-12-31

Executed from `omanest-247`, branch `docs/pilot-gate-matrix-247`, starting clean at
`6f3de62f7498cb3c2920da8d4a9e6d71e52f4037`, with Python 3.15.3. Only README and
these two new documents changed. No commit, push, PR or merge was performed.

| Check actually executed | Result / limit |
| --- | --- |
| JSON example command above | PASS, exit 0; syntax only. |
| Selected unittest command above | PASS, 12 tests: four ScenarioTests, seven RunnerTests, one TopologyTests. All three RelayTests excluded to keep checks socket-free. No Docker runtime or enforcement evidence. |
| `git diff --check` | PASS, exit 0 for tracked changes. |
| `git diff --no-index --check /dev/null docs/pilot-gate-protocol-247.md` and separately `git diff --no-index --check /dev/null docs/pilot-acceptance-matrix-247.md` | No whitespace diagnostics for new, untracked files. Each exits 1 because the file differs from `/dev/null`; this is not a runtime test failure. |
| `git diff --exit-code -- PLAN.md examples/shared-device.json tests/stage0-docker` | PASS, exit 0; reference plan, fixture and existing harness unchanged. |
| One-off local Python `pathlib`/`re` relative Markdown target check over README and these two documents | PASS, 14 file targets exist. Anchors and external URLs not checked; no network used. |
| Manual protocol/matrix review | C1–C7 and M01–M15 present; every runtime row UNRUN with absent evidence explicitly labeled. This review does not establish runtime correctness. |

The link check used only the following local reads (no saved validator or new
test suite):

```sh
python3 - <<'PY'
from pathlib import Path
import re
paths = [Path('README.md'), Path('docs/pilot-gate-protocol-247.md'), Path('docs/pilot-acceptance-matrix-247.md')]
checked = 0
for path in paths:
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        if '://' in target or target.startswith('#'):
            continue
        local = target.split('#', 1)[0]
        assert (path.parent / local).is_file(), (path, target)
        checked += 1
print(f'PASS: {checked} relative Markdown file targets exist (anchors and remote URLs not checked)')
PY
```
