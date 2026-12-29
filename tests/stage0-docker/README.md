# Stage-0 container integration harness

This harness tests the real Hub API and Rust client preview using fictional data.
It runs exactly two services: `hub` built from an explicitly supplied local Hub
checkout, and `desktop` built with the client from an explicitly supplied local
client checkout. The desktop is a synthetic Linux account/test environment, not
a graphical desktop. It does not establish GUI login isolation, Omarchy
enforcement, application or website blocking, usage accounting, or production
parent recovery. Production desktop acceptance testing remains unsupported here.

## Run

Use a trusted local Docker daemon running Linux containers, Python 3.11 or newer,
and Docker Compose with `build.additional_contexts` support. Both source checkouts
must be clean Git worktrees. The script rejects remote contexts and `DOCKER_HOST`.
Do not point it at household source modifications or state.

From the project root:

```sh
python3 tests/stage0-docker/run.py \
  --hub-source /absolute/path/to/omanest-server \
  --client-source /absolute/path/to/omanest-client
```

The source paths are required; there is no default Hub image or downloaded source.
The Hub uses its own Dockerfile. The desktop copies only the client's Cargo
manifests, lockfile and crates, and builds with `--locked`. It also runs the
client's workspace tests. The supplied Hub Dockerfile runs its tests and vet.
Base images are multi-architecture; there is no forced architecture. Building
requires registry and dependency access; runtime uses one internal network.
There are no sibling-repository edits or runtime host bind mounts.

For repeatable source selection, use the same clean revisions recorded by a
successful run. Base image tags and upstream package registries are not immutable,
so this is a reproducible procedure, not a bit-for-bit reproducible image build.
The private run record includes source commits and final image IDs. Review a
different source checkout and its Dockerfile before running it.

## Checks and boundaries

1. Validate Compose, build, and start only `hub` and `desktop` under a fresh
   `omanest-s0-<random>` project name. Verify the running containers have no
   published ports or bind mounts and share only the project-internal network.
2. Create synthetic A, B and Unassigned profiles through the parent API. Enroll
   two independent client states using the actual `omanest enroll` command:
   one assigned A+B and one assigned only A. Check single-use invitation replay
   rejection, `doctor`, exact cached assignment scope, `status`, and `profiles`.
3. Update A through the API, call `sync`, and check the revision and requested
   pause/minutes while B stays unchanged. Verify every device's `applied` and
   `lastAck` remain zero. No `/api/ack` request is made.
4. Check distinct non-root `parent`, `a`, and `b` accounts, private `0700` homes
   and client directories, and `0600` state files. A and B must be unable to read
   or write each other's private fixture files, read each other's cached state,
   or read/write the parent's private fixture. Verify owning-account access.
5. Stop the Hub. Both clients must report a failed sync while retaining identical
   cached state and readable profiles/status. Independently execute a command as
   parent without enrollment, restoring a parent-owned synthetic setting from a
   local pre-change fixture. Check that A/B files remain intact and private.
6. Restart the same Hub, reconnect both clients, revoke the shared assignment,
   verify its client removes `state.json` and refuses profile reads, verify the
   other enrollment still works, and re-enroll the revoked client. Check that
   the Hub still has no applied acknowledgements.
7. On success remove only this project's containers, network and state volumes.
   Build images/cache are retained, and the small private diagnostic record remains.

The test's `a` account hosts the A+B client; `b` hosts the dedicated-A simulation.
This deliberately tests device assignment scope separately from file ownership.
It is **not** profile-to-login mapping: the current client has no such feature.
Separate-computer behavior is simulated by independent enrollment/state, not
verified on a second computer. The parent check proves independent local account
access and fixture restoration while offline, not an installer rollback, OS
authentication flow, privileged recovery kit or restoration of enforced rules.

The relay listens only on `127.0.0.1:8787` **inside desktop**, forwarding TCP only
to `hub:8787`. It resolves the Hub again for each connection, closes on upstream
failure, and has bounded connection/lifetime timeouts. It never synthesizes a
successful response. It runs as its own non-root account. Other containers cannot
reach this loopback listener. This transport is for a trusted synthetic test:
the preview uses HTTP and does not authenticate the local service.

The desktop filesystem is read-only except its fresh named state volume. The
test supervisor enters as container root only to select Unix users, with
`SETUID`/`SETGID` capabilities; account commands clear supplementary groups.
Both services drop all other capabilities and set `no-new-privileges`. There is
no privileged mode, host network, Docker socket mount, host home mount or
published port. Docker administrators can access these synthetic credentials;
Unix permissions do not protect against administrators.

## Bounds, failures and diagnostics

Each host subprocess is bounded: Docker preflight 15 seconds, ordinary commands
30 seconds, build 900 seconds, startup 60 seconds, each scenario 90 seconds,
and teardown 20–30 seconds. Individual client commands have a 12-second bound;
HTTP requests and relay connections also time out. The entire sequence is finite.
If a command stalls, the runner kills only its own CLI process group. Killing a
Docker CLI cannot cancel or establish the daemon's outcome.

On a failed test, the runner attempts a bounded **stop**, retaining containers
and volumes for diagnosis. If stopping or successful-run teardown times out,
it reports uncertainty and makes no further removal attempt. It never prunes
Docker state, restarts the daemon, connects over SSH, or removes other projects.
An uncertain daemon can leave this project's containers running; they still have
no published ports. Do not blindly rerun cleanup until the daemon responds.

The terminal prints the unique project and a mode-`0700` diagnostic directory
under `~/.hermes/cache/scratch`, containing a mode-`0600` `run.json`. This has source revisions, final image
IDs (after startup), endpoint, stage, result and cleanup status; no credentials.
Command output is withheld on errors to prevent credential disclosure; only
explicitly allowlisted scenario error labels are shown. Credentials
pass through stdin and private container state, never command arguments, host
environment variables, URLs or committed fixtures. Retained volumes contain
synthetic credentials: do not upload, commit or share them.

After inspecting `run.json`, use its **exact** project name, local endpoint and
source paths to diagnose or remove a retained run. For example, substitute the
recorded values; do not run this literal placeholder:

```sh
HUB_SOURCE=/recorded/hub/path CLIENT_SOURCE=/recorded/client/path \
  docker --host unix:///recorded/local/socket compose --env-file /dev/null \
  -p omanest-s0-RECORDED -f tests/stage0-docker/compose.json \
  down --volumes --timeout 5
```

Manual Docker operations can stall too. Prefer the bounded Python runner's
`command` helper when automating diagnosis; do not print `/hub key`, invitations
or cached state. A failure is a failed/unverified scenario, never a passing result.

## Local validation

```sh
python3 -m unittest discover -s tests/stage0-docker -p 'test_*.py'
python3 -m json.tool examples/shared-device.json >/dev/null
HUB_SOURCE=/absolute/path/to/omanest-server \
CLIENT_SOURCE=/absolute/path/to/omanest-client \
  docker compose --env-file /dev/null -p omanest-s0-configcheck \
  -f tests/stage0-docker/compose.json config --quiet
git diff --check
```

Unit tests cover command timeouts, safe failure reporting and retention,
project uniqueness, topology, actual relay byte transport/half-close and upstream
failure, exact policy scope, pending acknowledgements, and fixture restoration.
Runtime results are reported separately; unit tests alone do not establish
integration success. No wire format changes are introduced: the API and client
use their existing schema version 1. The design-only shared-device JSON remains
unchanged and is not passed to the client as an installable policy.

## Verified local run — 2026-12-29

Executed on the local macOS Docker daemon, reporting `linux aarch64`, with clean
Hub source `c7fde48de973be7e8b14b01de1799b49df5502dc` and client source
`6a2ab894ccca3256214ede3a7d8dbea175b3d5bc`. The command above, with the explicit
local checkout paths, passed `online`, `offline`, `reconnect`, and teardown.
All 15 Python tests, the shared-device JSON check, Compose config validation,
and `git diff --check` passed. Image builds completed, including the source
Dockerfiles' Hub checks and client workspace tests.

Two initial runs failed in an embedded account helper before enrollment. A
regression test reproduced the newline escaping bug; after correction the fresh
run passed. Both failed projects were stopped, diagnosed and explicitly removed.
Label-filtered checks confirmed no containers, networks or volumes remained for
any of these three projects. Build images/cache and private credential-free run
records were retained. No remote daemon, SSH, sibling edits, commits or pushes
were used. Production OS/GUI isolation and recovery remain **UNRUN**.

MIT licensed, like the containing project.
