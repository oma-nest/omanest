# Fizzy #248 — Release 1 evidence and compatibility matrix

**REVIEW-ONLY · NO-GO · document revision 1 · no support claim.** No Release 1
combination is verified. This is a bounded documentation slice of
[PLAN §§3,7,8,9](../PLAN.md), following the [#247 protocol](pilot-gate-protocol-247.md)
and [matrix](pilot-acceptance-matrix-247.md). All release runtime rows remain
UNRUN. Source availability, passing models and historical preview runs are not
release acceptance. Read the [parent draft](parent-guide-248.md),
[privacy notice](child-privacy-notice-248.md) and [stop-ship gates](release-stop-ship-248.md).

## Audit baseline — 2027-01-01 UTC

The project started clean on `docs/release-evidence-gates-248` at merged #247
`3df956c1b392744d07b6a6a6065e75c1a4f6b262`. Both sibling working trees were clean
but stale. `git ls-remote origin refs/heads/main` showed newer remote tips;
`git fetch --no-tags origin main` updated refs only. Reads used `git show
origin/main:path`, never the siblings' checked-out files as the current baseline.
No checkout, sibling edit, build or sibling test was performed. These are exact
audited main commits, not release versions or an assertion about later main tips.

| Repository | Checked-out HEAD (not audited as current) | Audited upstream main / source |
| --- | --- | --- |
| Client | `6a2ab894ccca3256214ede3a7d8dbea175b3d5bc`, local `main` | `2d74a519c5ec0c0b200ac97a115394fae5a9371d` — [README](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/README.md) |
| Hub | `c7fde48de973be7e8b14b01de1799b49df5502dc`, local `feat/offline-hub-backup` | `2a95eeec9d0f6aea6600b079b1611fd60861c2a5` — [README](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/README.md) |

Source links below identify bytes read from Git; remote web pages were not opened.
The client [manifest](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/Cargo.toml)
labels unpublished crates `0.1.0`; that is not a supported installer version.
The Hub [go.mod](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/go.mod)
declares Go `1.26.12`; its [Dockerfile](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/Dockerfile)
uses mutable `golang:1.26-bookworm`. Neither a tested release image digest nor a
versioned installer was established. Rust `1.100.1` in the client README and
native macOS Rust/Cargo `1.101.0` in #246 are historical contexts, not target pins.

## Candidate combinations — none supported

`UNSELECTED` means a prerequisite version/digest is missing, not “latest.” H01–H06
are separate proposed Hub image tests. Every row requires both shared A+B and
dedicated laptop A; these are fictional accounts, with an independent parent on
each. Client ARM64 is not a selected Release 1 target. Do not infer it from an
ARM64 container. Windows/macOS are Hub hosts, not proposed managed desktops.

| ID | Host OS / version | Hub architecture / version | Client OS / architecture / version | Required topology | Status | Receipt | Exact blocker / source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H01 | Windows / UNSELECTED; Docker Desktop Linux containers / UNSELECTED | x86-64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / OS, kernel, login manager, browser and signed package UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | No image/lifecycle evidence; [§3](../PLAN.md) and #246 below |
| H02 | Windows / UNSELECTED; Docker Desktop Linux containers / UNSELECTED | ARM64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / all target versions UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | Host/engine/image combination not selected or exercised; #246 |
| H03 | macOS / UNSELECTED; Docker Desktop Linux containers / UNSELECTED | x86-64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / all target versions UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | Native/emulated image route unverified; historical ARM container receipt is insufficient |
| H04 | macOS / UNSELECTED; Docker Desktop Linux containers / UNSELECTED | ARM64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / all target versions UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | E01 uses older sources and no Omarchy desktop; #246 |
| H05 | Linux / distribution and version UNSELECTED; Engine/Compose UNSELECTED | x86-64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / all target versions UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | No pinned release host/client pair or install evidence; #246 |
| H06 | Linux / distribution and version UNSELECTED; Engine/Compose UNSELECTED | ARM64 / audited Hub commit, release digest UNSELECTED | Omarchy / x86-64 / all target versions UNSELECTED | shared A+B and laptop A | UNRUN | ABSENT | Separate image and cross-architecture lifecycle evidence missing; #246 |
| H07 | Isolated Arch Linux builder / snapshot and toolchain UNSELECTED | x86-64 build worker, separate from Hub / digest UNSELECTED | target x86_64-unknown-linux-gnu / package UNSELECTED | artifacts for shared A+B and laptop A | UNRUN | ABSENT | No Arch recipe/build or independent artifact verification; #246 |
| H08 | Apple silicon macOS / OS and emulator UNSELECTED | emulated x86-64 Arch worker / digest UNSELECTED | target x86_64-unknown-linux-gnu / package UNSELECTED | artifacts for shared A+B and laptop A | UNRUN | ABSENT | Emulated build compatibility/resource bounds and compatible prebuilt fallback unproven; #246 |

#246 source: [offline distribution assessment](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/docs/offline-distribution-feasibility.md).
For a future candidate, record host CPU separately from image architecture, native
versus emulated execution, OS/build/kernel, engine/Compose, browser/login manager,
Rust/Go/build dependencies, source and patch hashes, image/package digest and
signer identity. Missing versions block acceptance. Rows are an investigation
inventory; maintainers must choose and test a narrower support set explicitly.

## Lifecycle paths — required for each selected host/client pair

These are acceptance paths, not operational instructions. No released from/to
versions exist in this ledger. Expand each L row by H row, shared/laptop and
fresh/existing setup; pin exact from/to artifacts and state formats. Run dependent
isolation/control checks again after each transition. No implied N/A for a missing
implementation, nor substitution of fixture restoration for parent recovery.

| ID | Path / from → to | Required evidence | Status | Receipt | Exact blocker / source |
| --- | --- | --- | --- | --- | --- |
| L01 | Fresh or existing Omarchy → first signed install; versions UNSELECTED | Prerequisite refusals, settings backup, parent approval, account binding, device-generated identity, first applied controls on both computers | UNRUN | ABSENT | No installer/package or integrated service; #246, [M01–M05/M13](pilot-acceptance-matrix-247.md) |
| L02 | Supported installed version → newer candidate; both UNSELECTED | Atomic interrupted/reboot path; retain files, verified policy, bindings, counters and trust floors; current controls after upgrade/OS update | UNRUN | ABSENT | No upgrade executor or protected lifecycle; #246, M13 |
| L03 | Candidate → explicitly authorized compatible older version; both UNSELECTED | Security floor and format compatibility; no extra time, revived trust or lost work; safe interruption | UNRUN | ABSENT | No rollback executor/authority; signature alone insufficient; #246 |
| L04 | Lost Hub → clean isolated host; backup format/versions UNSELECTED | Inspect reviewed settings, re-claim under new trust, rotate credentials and re-enroll; no restored revocations/approvals auto-activate | UNRUN | ABSENT | Plaintext backup only; restore rollback revives authority; [#239](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/docs/encrypted-backup-design.md) |
| L05 | Restricted/offline computer → independent parent recovery; candidate UNSELECTED | Both computers recover without Hub, phone, child UI or child password; compare original settings and file ownership/hashes | UNRUN | ABSENT | No production parent recovery; snapshot rescue cannot pass; [M14](pilot-acceptance-matrix-247.md) |
| L06 | Installed candidate → prior unmanaged setup; candidate UNSELECTED | Parent-only removal of owned resources; preserve personal files and original Omarchy; verify ordinary offline login and residue inventory | UNRUN | ABSENT | No uninstall/ownership receipts; #246, [M14–M15](pilot-acceptance-matrix-247.md) |
| L07 | Package download or USB transfer → renewed invitation with same package; versions UNSELECTED | Verify provenance/target before enrollment; reject mismatched/expired/replayed bundles; renewal never rebuilds or embeds reusable secrets | UNRUN | ABSENT | Synthetic plan only; no bundle/production trust onboarding; #246 |

## Existing evidence — sanitized summaries, not new runtime receipts

PASS below applies only to the named historical test. FAIL can be a test failure
or a demonstrated product gap; the distinction is explicit. Raw logs, images,
databases and credentials were not opened or copied. Where the source reports a
private artifact, that artifact has not been independently verified in #248.

| ID | Evidence class / source | Recorded result and actual limit | Release implication |
| --- | --- | --- | --- |
| E01 | Historical project [Stage-0 receipt, 2026-12-29](../tests/stage0-docker/README.md) | PASS reported: online/offline/reconnect/teardown on macOS, Linux aarch64 containers; Hub `c7fde48de973be7e8b14b01de1799b49df5502dc`, client `6a2ab894ccca3256214ede3a7d8dbea175b3d5bc`. Host OS/Docker versions and public image hashes absent. Two initial runs FAIL before enrollment on helper newline escaping; correction and cleanup reported. | Preview scope/cache/Unix fixtures only. Two enrollments in one desktop container are not two computers or authenticated profile bindings. No current-main rerun. |
| E02 | Historical [#246 receipt](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/docs/offline-distribution-feasibility.md) | Stub RED: 42 failures/5 passes; model GREEN: 47 passes. Reviewer default Python 3.9.6 FAIL on import; explicit Python 3.15.3 PASS 47. Native Darwin 25.6.0 arm64 context, no Arch artifact. | Synthetic booleans assume signature authority, approval, state and time; no installation proof. |
| E03 | Historical [client app assessment](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/README.md) #242/#243 | App fixture tests demonstrate successful direct/handler/allowed-app/shell/path bypass of launcher filtering: strict-app criterion FAIL. Website model classifies supplied routes; omitted evaluator calls are synthetic, not observed browser bypasses. | Strict apps and websites NO-GO. No runtime enforcement receipt for either machine. |
| E04 | Source plus historical [Hub restore characterization](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/docs/encrypted-backup-design.md) | Tests reported PASS by reproducing revived legacy parent access, logged-out/replaced sessions, device tokens, policies and UID approvals after old-database restore. Security criterion FAIL. | Production restore is blocked, including encrypted copies; decryption does not establish freshness. |
| E05 | Historical [#245 receipt](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/docs/local-reporting-245.md) | Six model tests PASS after stub failures; filtered regressions reported 27 skip lines. Listener callers and migration/history/legacy-restore/storage cases excluded; unfiltered suite not run for #245. | Test-only totals/requests; no authenticated ingestion, persistent retention/deletion, actual grants or applied ACK. |
| E06 | Source/historical [client experiments](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/README.md) #237/#240/#241/#244 | Pinned TLS is default-off library work; probes select with access/applied false; time model trusts caller inputs and has co-restore/forged-input limits; UI is fictional. Reported VM UEFI/SSH result explicitly has lifecycle_supported:false. | No production transport, OS identity/time, UI survival, lifecycle or parent recovery. No VM or screenshot inspected in #248. |

## Compatibility boundaries at the audited commits

- Default client enrollment/sync/watch and account preview retain legacy schema-1
  policy. The [schema-1 example](../examples/shared-device.json) is design-only;
  it is not accepted installation input and is not the full production contract.
- Both mains include #238's opt-in `website-mode-v1`: envelope `wireVersion:1`,
  `websiteMode:approved-only`, with `policy.schemaVersion:1`. Only the policy body
  is cached; opening old state does not rewrite it. Default sync stays legacy.
  Opt-in calls reject missing/unknown versions/modes and legacy responses without
  fallback. A legacy Hub cannot satisfy that opt-in path. No host/subdomain,
  redirect or blocked-sites enforcement follows from the envelope. Historical
  cross-worktree HTTP/cache tests do not verify this exact merged pair at runtime.
- UID approvals use separate `snapshotVersion:1`; local-pairing contract v2 is a
  document/fixture version, not policy schema 2. Asserted UIDs and the unsigned
  user cache are not protected account authority. Source:
  [Hub pairing](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/docs/local-pairing-v2.md)
  and [client pinned API](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/docs/experimental-pinned-hub.md).
- Schedules, bedtime, grants, blocked-sites mode and production recovery remain
  contract/integration gaps. #245's one-hour request model is not an agreed wire
  contract. Any eventual change needs a version, compatibility/migration notes,
  examples and coordinated client/Hub review before fields are removed. #248
  changes no wire/cache/backup format, example or shared PLAN; MIT is unchanged.

## Required future receipt fields

Use the [#247 evidence template](pilot-acceptance-matrix-247.md) per expanded row.
Required: row/run/date/operator/reviewer and authorization reference; all three
source commits and patches; exact host/client versions and architecture/emulation;
artifact/configuration hashes; topology/account scope; from/to versions and formats;
expected behavior; exact sanitized actions and exit codes; observed outcome and
status; desired/fetched/applied/ACK distinction; parent/sibling checks; offline and
reboot results; cleanup/residue; evidence path/hash/owner/deletion deadline; blocker
and follow-on link. Publish only reviewed text, synthetic hashes, numeric totals
and denial categories. Never publish credentials, raw state, activity screenshots,
keystrokes, browsing history or real child details.

Statuses are UNRUN, BLOCKED, PASS, FAIL, or N/A with an explicit reviewed scope
reason. No blank field or placeholder is a PASS. Runtime rows here use UNRUN and
ABSENT; blockers are recorded separately. A future PASS needs observed evidence
and human review, not a checked box or a validator. No mandatory control on either
computer can be waived. Current decision: **NO-GO**.

## #248 local validation receipt

Executed 2027-01-01 UTC with Python 3.15.3, from the clean project baseline above.
Only README and the four #248 Markdown files changed. At the time of these checks, no commit, push or PR had occurred.
Git ls-remote and fetch for the two main refs were the only network actions; no
network configuration changed. No sibling test, service, Docker/VM run, privileged action, signing or
release was attempted.

| Check actually run | Result / limit |
| --- | --- |
| Relative Markdown target/anchor and release-table check below | PASS: 5 files, 33 relative file targets, 1 local heading anchor, 26 H/L/S rows with required columns/nonempty fields and UNRUN/ABSENT, 8 follow-on slices. External URLs not requested; no runtime correctness certified. |
| `python3 -m json.tool examples/shared-device.json >/dev/null` | PASS, exit 0; syntax only. |
| Bounded unit invocation below | PASS, exit 0: 12 tests (4 ScenarioTests, 7 RunnerTests, 1 TopologyTests); 20-second process deadline. Relevant to cited scope/Pending/fixture recovery and safe diagnostic boundaries only. |
| `git diff --check` | PASS, exit 0 for tracked changes. |
| `git diff --no-index --check /dev/null <new-document>`, once for each of the four #248 documents | No whitespace diagnostics; exit 1 means new file differs from /dev/null. Also checked final newline/trailing whitespace in all five files with Python below. |
| `git diff --exit-code -- PLAN.md examples/shared-device.json tests/stage0-docker` and `git status --short` | PASS: plan, example and harness unchanged; only the five intended Markdown paths changed. Sibling status remained clean, with checked-out branches/HEADs unchanged. |

Exact unit selection and timeout wrapper:

```sh
python3 -B - <<'PY'
import os
import subprocess
import sys
command = [sys.executable, '-B', '-m', 'unittest', '-v', 'test_scenario.ScenarioTests', 'test_harness.RunnerTests', 'test_harness.TopologyTests']
env = dict(os.environ, PYTHONPATH='tests/stage0-docker', PYTHONDONTWRITEBYTECODE='1')
result = subprocess.run(command, env=env, timeout=20)
raise SystemExit(result.returncode)
PY
```

All three `test_harness.RelayTests` were excluded:
`test_only_fixed_loopback_listener_and_fixed_upstream`,
`test_bidirectional_bytes_and_half_close`, and
`test_upstream_failure_closes_without_fake_response`. The selected tests use
local subprocess/tempfile and static fixture assertions; Docker actions are
captured as callbacks, never executed. No full discovery, relay/socket tests,
client/server builds or tests, TLS/key/signing fixtures, Compose checks, network
runtime, OS/GUI controls, installation or recovery were run. Unit fixture recovery
does not establish actual parent recovery.

Exact one-off document checker (no installed validator or new test suite):

```sh
python3 -B - <<'PY'
from pathlib import Path
import re

paths = [Path('README.md')] + sorted(Path('docs').glob('*248.md'))
assert len(paths) == 5
links = 0
anchors = 0
for path in paths:
    body = path.read_text()
    assert body.endswith('\n'), path
    assert all(line == line.rstrip() for line in body.splitlines()), path
    for target in re.findall(r'\]\(([^)]+)\)', body):
        if '://' in target:
            continue
        name, _, anchor = target.partition('#')
        destination = path.parent / name if name else path
        assert destination.is_file(), (path, target)
        links += 1
        if anchor:
            headings = re.findall(r'^#+ (.+)$', destination.read_text(), re.M)
            slugs = [re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings]
            assert anchor in slugs, (path, target)
            anchors += 1

matrix = Path('docs/release-evidence-matrix-248.md').read_text()
gates = Path('docs/release-stop-ship-248.md').read_text()
specs = [
    (matrix, 'H', 8, ['ID', 'Host OS / version', 'Hub architecture / version',
        'Client OS / architecture / version', 'Required topology', 'Status',
        'Receipt', 'Exact blocker / source'], 5, 6),
    (matrix, 'L', 7, ['ID', 'Path / from → to', 'Required evidence', 'Status',
        'Receipt', 'Exact blocker / source'], 3, 4),
    (gates, 'S', 11, ['ID', 'Gate / required observation', 'Status', 'Receipt',
        'Current blocker', 'Follow-on slice'], 2, 3),
]
total = 0
for body, prefix, count, header, status_index, receipt_index in specs:
    tables = [[cell.strip() for cell in line.strip('|').split('|')]
              for line in body.splitlines() if line.startswith('|')]
    assert header in tables, (prefix, 'required columns')
    rows = [row for row in tables if re.fullmatch(prefix + r'\d{2}', row[0])]
    assert [r[0] for r in rows] == [f'{prefix}{i:02}' for i in range(1, count + 1)]
    for row in rows:
        assert len(row) == len(header) and all(row), row
        assert row[status_index] == 'UNRUN', row
        assert row[receipt_index] == 'ABSENT', row
    total += len(rows)
assert '**NO-GO**' in matrix and '**NO-GO**' in gates
assert [m.group(1) for m in re.finditer(r'^\| (F\d{2}) \|', gates, re.M)] == [
    f'F{i:02}' for i in range(1, 9)]
print(f'PASS: {len(paths)} Markdown files; {links} relative targets, {anchors} anchors; '
      f'{total} release rows with required fields and UNRUN/ABSENT; 8 follow-on slices')
PY
```
