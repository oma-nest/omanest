# Parent guide and troubleshooting — review draft #248

**Preview only · Release 1 NO-GO.** OmaNest currently saves and downloads requested
rules. It does not protect a child's session. Do not install experimental
restrictions on a daily-use computer or use real child information. This guide
does not authorize a pilot, installation, network exposure or recovery operation.
It describes the [audited source versions and evidence limits](release-evidence-matrix-248.md),
not a currently running system. Release prerequisites are in the
[stop-ship checklist](release-stop-ship-248.md).

## Before installation — future Release 1 prerequisites

There is no supported signed installer or tested release combination yet. A future
guide must identify an exact tested Windows/macOS/Linux Docker host and Hub image,
Omarchy x86-64 version, kernel, login manager, managed browser and package version.
An ARM Hub image does not imply an ARM client. Fresh and existing Omarchy systems
need separate results; Apple silicon source-build emulation needs its own proof.

Before any future installation, a parent must have a separate, unmanaged local
administrator account with tested offline console access on each computer, a
backup of affected settings and personal files, and version-specific recovery
instructions held outside managed accounts. Each child needs an authenticated
non-admin Linux account; switching an avatar or layout is not authentication.
Shared A+B and dedicated laptop A need independent enrollments. A's allowance is
per computer, not pooled. Missing isolation or recovery stops installation.

Release 1 also needs trusted HTTPS/phone onboarding, a verified signed package,
independent signing-key trust, a short-lived single-use invitation containing no
parent credential or reusable device secret, and device-generated identity.
Pairing must compare both screens and require parent approval. Ready must wait
for observed time, app and site controls for every assigned account. These are
planned requirements, not features supplied by the current preview. USB delivery
of a future package would not establish offline enrollment.

## What the current preview can tell you

The source describes a trusted development preview on loopback HTTP only. The Hub
requires Linux containers and private persistent storage; its native storage code
requires Linux/macOS permissions. The Rust CLI is unprivileged, with Rust/Cargo
needed to build from source. These prerequisites do not establish Windows/macOS
client support or a release installation path. No setup commands are supplied here.
Exact preview behavior is documented in the pinned
[Hub README](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/README.md)
and [client README](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/README.md).

| Observation | What it establishes | What it does not establish |
| --- | --- | --- |
| Hub says paired after invitation redemption | Preview device bearer was issued; historical handler tests cover single use, ten-minute expiry and device scope | A compared pairing phrase, device certificate, trusted HTTPS or authenticated child login |
| Client `doctor` succeeds | Local storage check and Hub health response | Device authentication or enforced rules |
| Client `status` shows enrollment/revision/sync age | Saved state can be read; this command does not contact the network | Current connection, live remaining time or application of that revision |
| Cached `profiles` shows rules | Requested rules downloaded previously; names/rules are private data | Active timer, app restriction or website filtering |
| `account-preview` selects an effective UID's profile online | Preview policy and complete asserted UID approvals agree for that read | Safe OS account lifecycle, offline login authority or enforcement |
| Dashboard Pending / applied and lastAck zero | Expected with the preview CLI, which sends no applied ACK | A fault to repair by manually sending an ACK |

Source tests and historical receipts verify only those limited preview behaviors.
No fresh enrollment or running-system status was checked in #248. A test client's
ACK, if present, is only its report. Never call it independent enforcement proof.

## Offline use, recovery and safe stop

In the current preview, loss of the Hub leaves a readable cached policy. Polling
fails or backs off; no controls continue enforcing because none were enforcing.
The account preview deliberately has no offline cache fallback. Revocation cannot
recall an offline copy. On a later denied policy request (401/403), the CLI removes
its enrollment and snapshot. Other sync failures preserve the cache.

Future Release 1 must preserve verified rules and counters offline through reboot,
show changes as Pending until actually applied, reconcile usage exactly once and
keep parent recovery independent of Hub, phone and child UI. A synthetic fixture
restore and a VM snapshot rescue do not establish that recovery. There is no
production offline parent-recovery procedure to follow today.

For an already authorized disposable preview, stopping its foreground watcher
with its ordinary interrupt ends polling only. Closing or locking the dashboard
clears page memory, not a server session. Stopping the Hub leaves its persistent
database; stopping is not deletion or revocation. This document initiates none of
those actions. Do not treat pause, window closure or cache removal as a safety
control. If a future test loses isolation, exposes a secret, locks out the parent,
loses work or shows a bypass, stop further test actions and follow its previously
verified local parent recovery manifest. If that fails, record recovery FAIL even
if a separately authorized rescue succeeds; do not improvise privileged commands.

## Troubleshooting draft

| Symptom | Interpretation and safe next decision |
| --- | --- |
| Phone cannot reach the preview | Loopback-only is intentional. Do not publish the port or change LAN/VPN routing. Production phone HTTPS remains blocked. |
| Pending remains after a successful download | Expected: there is no enforcing service or applied ACK. Do not synthesize an ACK or promise protection. |
| Invitation expired, reused, or credential lost after pairing | Preview invitations are single-use and expire after ten minutes on Hub time. A trusted parent operator must review the exact test device before revocation/replacement; never copy another device's state or paste secrets into a report. |
| Existing dashboard key fails after local claim | Claimed preview HTTP requires the current eight-hour session. Lock is not logout; local login replaces the old session. There is no production password-reset or key-rotation flow. Use the pinned preview documentation only within separately authorized scope. |
| Account mapping disappears after a rule edit | Hub edits invalidate that device's complete approval set, even for a name edit. Reinspection and parent review are required; guessed UIDs or reused old approval data are unsafe. |
| Hub unavailable or cached rules old | Cache age is last successful download, not live enforcement. New approvals are unavailable. Do not delete state to get a fresh allowance. |
| Old backup opens successfully | It may revive revoked tokens, sessions or mappings. Stop treating it as authoritative; production restore must await new-trust recovery, never direct restore/start. |
| Wrong architecture, update failure or rollback request | No supported package transition exists. Preserve the bounded sanitized failure record and leave the release gate blocked; do not try generic installer/removal commands. |

## Data deletion and removal

The [child notice](child-privacy-notice-248.md) lists current data and the unimplemented
30-day/export/deletion plan. Hub records persist in SQLite; the client stores a
plaintext device token and snapshot in private `state.json`. A Hub stop preserves
the volume. Device revocation removes current server credential authority but
does not erase profile/device records, offline caches, backups or prior exports.
The CLI's denied-fetch cleanup removes its state file, not every copy. Browser
Lock is neither record deletion nor session revocation.

There is no scoped child-data deletion workflow, retention job, production restore
CLI or parent-only uninstall restoring the prior desktop. Before future test
cleanup, inventory only that run's state, caches, volumes, backups and copies;
preserve personal files and unrelated work; record what was removed or retained
and any pending revocation. No broad deletion recipe belongs in this draft.
Deletion cannot promise secure erasure from snapshots/media. A future uninstall
must restore prior settings without deleting anyone's home or personal files.

For help, share only the row ID, source/version identifiers, categorical error and
a manually sanitized text description using fictional `child-a`, `child-b` and
`school.example`. Never attach state files, invitations, keys, databases, activity
screenshots or browsing history. This guide and the project remain MIT licensed.
