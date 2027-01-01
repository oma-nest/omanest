# Fizzy #247 — synthetic household pilot gate protocol

**HUMAN-REVIEW-ONLY · NO-GO · runtime UNRUN · protocol revision 1.**
This is a review artifact for PLAN §8 Stage 3, not permission to start a household
pilot. No person playing a child role is a child: adult operators use fictional
accounts and disposable files only. No daily-use computer or actual household is
eligible. Even completing this protocol would require a separate human decision
before any household proposal; it would not authorize one.

This change authors documents and runs offline repository checks only. It does
not install, provision accounts, launch Docker/VMs/services, touch a host Docker
socket, sign anything, change LAN/VPN settings, contact production endpoints or
collect child data. Future actions below are **proposed and UNRUN**, not commands
to execute now. Consent recorded for other cards does not authorize this protocol.

Read with [PLAN §§3–5 and §8](../PLAN.md), the
[shared-computer criteria](shared-computer.md),
[Stage-0 VM runbook](stage-0-vm-runbook.md), and the
[acceptance matrix](pilot-acceptance-matrix-247.md). PLAN and the
[schema-1 design fixture](../examples/shared-device.json) are unchanged. Protocol
revision 1 versions this document only: no wire, cache, grant or installer format
is introduced. Do not load the design fixture as a client policy.

## Evidence baseline, read locally without fetching

The following are source/document observations, not newly executed runtime tests.
Local sibling worktrees were read-only and clean at these revisions. Feature
worktrees are not asserted to be merged, released or mutually deployable.

| Source pin / artifact | Existing evidence and its limit |
| --- | --- |
| Project `6f3de62f7498cb3c2920da8d4a9e6d71e52f4037`, [Stage-0 Docker README and sources](../tests/stage0-docker/README.md) | Records a 2026-12-29 macOS/Linux-aarch64 run with Hub `c7fde48de973be7e8b14b01de1799b49df5502dc` and client `6a2ab894ccca3256214ede3a7d8dbea175b3d5bc`: online/offline/reconnect/teardown passed. This is historical evidence, not a #247 rerun. |
| Same harness, `scenario.py`, `run.py`, `relay.py`, Compose/Dockerfile and unit tests | Actual preview enrollment, exact assignment/cache scope, pending ACKs, Unix fixture privacy, cache retention, revocation and local parent fixture restoration. Two enrollments in one desktop container simulate two devices. Account `a` hosts A+B; `b` hosts laptop-A. These are not authenticated profile/login bindings or two physical computers. No GUI, time/app/site enforcement or production rollback is proven. |
| [Client base README at `6a2ab89`](https://github.com/oma-nest/omanest-client/blob/6a2ab894ccca3256214ede3a7d8dbea175b3d5bc/README.md); [Hub base README at `c7fde48`](https://github.com/oma-nest/omanest-server/blob/c7fde48de973be7e8b14b01de1799b49df5502dc/README.md) | Loopback HTTP preview; requested rules and cache only. Client sends no applied ACK. Hub's plaintext offline backup is not a production restore/recovery kit. |
| [Client feature README at `89e7496`](https://github.com/oma-nest/omanest-client/blob/89e7496f833cb19d840140f4461c9bf2e2a6edc0/README.md), local `omanest-client-246` | #237 pinned TLS is a default-off library experiment. #238 adds an opt-in approved-only envelope, not browser matching. #240 has account selection, verification/inspection and service probes, not integrated enforcement. Reported VM UEFI/SSH boot explicitly leaves lifecycle unsupported. No real login, protected counters or independent parent recovery is established. |
| Same client, `tests/time-accounting/README.md`, app/site/UI sections in README | #241 models counters with caller-supplied identity/time/recovery; rollback and forged-input limitations remain. #242 demonstrates launcher-only bypasses with fictional native programs; strict apps NO-GO. #243 classifies supplied hosts/routes; alternate-route omissions are synthetic, not observed browser bypasses; strict websites NO-GO. #244 local-file layouts and viewport checks prove presentation only. |
| Same client, [offline distribution assessment](https://github.com/oma-nest/omanest-client/blob/89e7496f833cb19d840140f4461c9bf2e2a6edc0/docs/offline-distribution-feasibility.md) | #246 reports 47 synthetic plan tests. Build/signature/approval assumptions do not prove installation. Arch packaging, installation, upgrade, rollback, recovery and uninstall UNRUN. No supported distribution matrix exists. |
| [Hub feature README at `14df663`](https://github.com/oma-nest/omanest-server/blob/14df6630031757ac3d45ec3232c2d6627fc648f6/README.md), local `omanest-server-245`, and `docs/local-pairing-v2.md` | Local claim/sessions, asserted UID approvals and handler/TLS fixtures do not supply production phone onboarding, LAN HTTPS or OS identity. Whole-database restore can revive old trust, approvals and revocations. Passing counterexample tests expose a blocker. |
| Same Hub, [reporting/request model](https://github.com/oma-nest/omanest-server/blob/14df6630031757ac3d45ec3232c2d6627fc648f6/docs/local-reporting-245.md) | #245 test-only scoped totals, interval deduplication and request decisions assume identity and trusted time. No persistent ingest, authenticated request workflow, actual grant, UI reporting or enforcement ACK. Model request expiry of one hour is not a production contract. |
| Same Hub, [backup/recovery design](https://github.com/oma-nest/omanest-server/blob/14df6630031757ac3d45ec3232c2d6627fc648f6/docs/encrypted-backup-design.md) | #239 synthetic staging/streaming/quarantine work does not implement production recovery. Proposed recovery reviews data under new trust; no automatic reactivation or external freshness service in version one. Encryption alone does not make old settings current. |

Immutable URLs identify the locally read bytes; they were not visited. No sibling
test suite was run for #247. A source test PASS, synthetic model result, cached
policy, selected profile, screenshot of a fixture UI, or ACK cannot satisfy an
enforcement row in the matrix.

## Consent and safety prerequisites — all outstanding

Before even scheduling a future synthetic rehearsal, a human reviewer must fill
each item below in a private action manifest. `UNSET`, inferred consent, or a
generic “approved” is insufficient. Use role aliases in shareable evidence;
private consent records identify the responsible adults. Never record passwords,
device secrets or recovery material in the manifest or repository.

| Gate | Exact required record and approval scope | Current decision |
| --- | --- | --- |
| C1 — people and accounts | Responsible adult operator, independent reviewer, owners of each test device and network; dated consent, expiry and withdrawal/stop method. Enumerate each account label, observed UID/account incarnation, device, profile, admin/non-admin status, and permission to create/bind/remove only those synthetic accounts. No child participation, real names or reused household profiles. | UNSET / blocked |
| C2 — devices and changes | Inventory `pilot-shared`, `pilot-laptop`, `pilot-phone`, isolated `pilot-hub` and fixture host; private asset mapping, ownership and dedicated/disposable status. Pin OS/architecture/kernel/login manager/browser/service/build versions and candidate digests. List every proposed setting/file/service/account change, baseline backup, exact command or menu action, actor, deadline and inverse. No `/usr/share/omarchy` replacement, host home mounts, shared clipboard, personal phone accounts or production volumes. | UNSET / blocked |
| C3 — network | Network owner approves the exact isolated lab LAN segment, VPN peers, routes, destination address/port allowlist, fixture DNS records and reversible rules. Private manifest holds concrete addresses; public artifacts retain `.example` aliases only. Record original routes, DNS, firewall and phone certificate/profile settings, change window and restoration steps. No household routing, public ingress, port forwarding, broad subnet access, cloud relay or production destination. Current HTTP preview must never be exposed to LAN/VPN. | UNSET / blocked |
| C4 — independent rescue | On both computers prove a separately authenticated, unmanaged parent console/admin route offline with Hub, phone and child UI unavailable; record elapsed recovery and marker preservation. Rehearse restore on a disposable clone, retain original settings and offline instructions outside managed accounts. Snapshot rescue is secondary and cannot substitute for parent recovery. | UNRUN / blocked |
| C5 — candidate readiness | Supply passing Stage-0 VM gates I1–I4, E1–E5, D1–D7 and G4 for shared and dedicated candidates; reviewed account/privilege boundary, protected counters, actual time/app/site controls, trusted-time behavior, startup enforcement and parent-only restoration. Include preceding Hub acceptance evidence: stale edits, expired/replayed invitations, scoped credentials, persistence and safe restore. No synthesized ACKs or caller assertions as substitutes. | UNRUN / blocked |
| C6 — network/enrollment readiness | Independently reviewed production-capable parent authentication, HTTPS/trust onboarding on the test phone, trusted bundle provenance and package verification, pairing approval, device-generated identity, revocation and offline recovery. These are prerequisites to later use, not authorization to build, sign, install or onboard now. A default-off TLS library or loopback relay does not satisfy this gate. | UNRUN / blocked |
| C7 — evidence and rollback approval | Approve the precise action manifest, matrix repetitions, thresholds below, collection allowlist, protected storage, retention deadline and cleanup inventory. Set maximum recovery time and an independent stop contact before starting. Reviewer confirms the candidate can represent every required rule without new invented wire fields. | UNSET / blocked |

On the shared computer, propose `pilot-parent` (unmanaged administrator),
`pilot-a` → `child-a` and `pilot-b` → `child-b` (distinct authenticated non-admin
accounts, no automatic login). On the laptop, use a separate `pilot-parent`
administrator and `pilot-a` → `child-a`; no B assignment. Numeric UIDs are observed
and approved per device, never copied as identity. Check sudo/polkit, groups,
Docker access, writable privileged paths and account reuse, not just `wheel`.
Phone is parent-only, with an isolated browser profile and no child credential.
Distinct enrollments/keys are required; copying client state is forbidden.

## Controlled scenario — proposed inputs, not configuration

Use the example's Guided A / Standard B and rule differences. The normal example
has A = 60 minutes and B = 90 minutes. For timed rehearsal cases only, explicitly
approve A = **6 minutes per device** and B = **9 minutes on shared**, as in the
Stage-0 runbook. Do not edit the example. A's two six-minute budgets are independent;
consuming shared time cannot consume laptop time, and no combined countdown is
valid. Review labels wherever limits, usage or approvals are displayed.

Use only synthetic drawings, private marker files, a pinned harmless drawing app,
managed browser and game stand-in. Record executable identities and handler paths.
A permits drawing/browser and `school.example`; B additionally permits the game
and `games.example`. Serve static `SCHOOL-OK` / `GAMES-OK` pages locally with access
logging disabled. Include a link and redirect from school to games, an unlisted
`sub.school.example`, and a private fixture-address probe. Require exact-host
allowlisting, destination rechecks and unlisted-address denial for the proposed
approved-only run. These are proposed test semantics, not implemented schema-1
matching. A blocked-sites mode needs a separate reviewed contract and run; do not
infer it from approved-only results or the #243 model.

Use a declared household time zone (`Etc/UTC` for the initial timed cases), pinned
idle threshold and independent monotonic stopwatch. Proposed tolerances are at
most five seconds charging error per measured interval, five seconds to restrict
after expiry, and five seconds total excluded-time charge per lock/idle/sleep
interval. Online edits should visibly apply and converge within 30 seconds after
stable connectivity. Record actual latency; missing measurement is UNRUN. The
reviewer must accept these experiment thresholds before execution; they are not
new product guarantees. Clock/DST cases need a separately pinned calendar and
`America/New_York` transition manifest; UTC success does not cover DST.

For a 15-minute request, choose exactly one named child/device pair, a request ID,
creation time, expiry and explicit parent decision. Proposed approval adds 900
seconds to that pair once, without changing B or A's other device. Repeat on the
other device. Test decline, repeated submission/decision, offline unavailability,
expiry and stale decision. Bedtime remains fixed: a grant with ten minutes left
before bedtime permits at most those ten minutes. **Request lifetime, grant
scope/expiry and transport remain specification gaps**; do not adopt #245's
one-hour fixture expiry or implement a wire format here. Stop until a reviewed
cross-component contract can express this scenario.

## Execution order and decisions — future work only

1. Review C1–C7 and the outstanding gaps below. Any missing consent or prerequisite
   yields NO-GO; do not execute dependent rows. Current result is NO-GO.
2. Only in a separately authorized synthetic session, establish the baseline and
   offline rescue before restrictions. Record artifacts, original settings and
   synthetic file hashes. Then execute M01–M05 on both machines.
3. Execute LAN and VPN rows only after C3/C6 pass. Use the phone on the isolated
   test LAN, then a separately isolated uplink through the approved private VPN.
   Verify the intended route without traffic capture. No HTTP fallback or reuse
   of the Docker relay as a production transport. Execute M06–M09.
4. Execute the outage/time/UI cases, then independent recovery and cleanup
   (M10–M15). Check sibling/parent access after each disruptive row. Restore the
   known baseline between independent cases; never restore within a persistence,
   retry or reconciliation case, because it would conceal state-loss bugs.
5. Reviewer inspects every required expansion and evidence record. Only a complete
   set of observed passes plus verified cleanup can yield “synthetic rehearsal
   accepted for this exact version matrix.” FAIL, BLOCKED, UNRUN, an unresolved
   safety gap or unjustified N/A means NO-GO. This still does not authorize a
   household pilot, release or broader compatibility claim.

## Stop criteria and post-run cleanup

Stop immediately on consent withdrawal, an unexpected real account/endpoint,
secret in evidence, parent lockout, sibling file/session exposure, unexpected
admin privilege, unrestricted missing-policy login, app/site bypass, incorrect
budget scope, lost work, revived revoked trust, extra allowance on replay/clock
rollback, false Ready/applied state, or failure to meet an approved threshold.
Missing evidence or unsupported behavior blocks the row; do not relax the gate
or substitute a simulated observation. Stop on stalled actions at their manifest
deadline; uncertain cleanup remains unresolved, never silently retried as success.

Stop further test use and invoke the previously tested local parent recovery.
Keep only the minimal sanitized failure record. Isolate only the test network via
its approved rollback, preserving console access. If independent recovery fails,
use the disposable snapshot/rescue route and record recovery **FAIL**, even if
rescue succeeds. No broad process kills, global pruning or unrelated cleanup.

After success, failure or cancellation, complete M15 against the inventory:

- Restore prior settings and confirm ordinary offline parent/child-role logins;
  compare synthetic file hashes and ownership before deleting any fixture.
- Revoke only test invitations, sessions and device identities; revoke VPN test
  peers and remove only temporary phone trust/browser profiles after recording
  outcomes. Deleting a file is not revocation; unavailable Hub revocation remains
  pending, with isolated test state retained securely until resolved.
- Restore the exact approved DNS/routes/firewall settings and confirm no test
  listener, route, service or auto-start remains. Do not remove pre-existing trust
  or settings. Decommission only disposable test devices/accounts after recovery
  and preservation checks; never delete a user's home as a rollback technique.
- Inventory and remove only run-owned fixtures, caches, volumes, snapshots,
  credentials and backups at the approved deadline. No host Docker socket is
  needed by this protocol; no Docker execution is authorized by #247. Historical
  Stage-0 resources/cache are outside this cleanup scope.
- Retain a manually sanitized text report and hashes in approved protected
  storage. Record artifact owner, exact retention/deletion date, observed cleanup
  results and any retained item with reason/deadline. Deletion is not a claim of
  secure erasure from snapshots or media. Uncertain residue blocks closure.

## Follow-on gaps and compatibility boundaries

Before execution, resolve and link evidence for integrated Omarchy login/service
protection, real account lifecycle, time source/counters, app mediation and browser
coverage, phone HTTPS/trust and parent auth, authenticated requests/grants with
durable deduplication, protected offline reconciliation, rollback and independent
parent recovery. Pin tested host/client/update combinations; do not promise
arbitrary hardware based on containers or a UEFI boot.

PLAN requests schedules/bedtime, grants, blocked-sites mode and production
recovery but the design fixture/preview cannot represent or enforce all of them.
Idle threshold, hostname semantics, request lifetime, grant targeting, offline
validity and suspect-clock recovery still need explicit decisions. #239's new-trust
recovery direction has no production import/re-claim path. Record these as gaps;
do not silently revise PLAN, patch sibling repositories or invent policy fields.
Any eventual wire change needs its own schema/envelope version, compatibility and
migration notes, examples and coordinated client/server review before removal of
legacy fields. This document changes none of those contracts. MIT remains in force.
