# Your information in OmaNest — draft #248

**This is a preview, not a finished product.** It does not enforce time limits or
block apps or websites. Adults testing it must use made-up people such as
`child-a` and `child-b`, and made-up sites such as `school.example`. They should
not put your real information into this preview.

## What the preview saves now

The Hub is the adult's local test server. It saves names entered for profiles and
computers, their IDs, which profiles belong to each computer, and the requested
rules: minutes, layout, pause setting, app names and allowed website names. These
website names are a rule list, **not a list of sites you visited**.

It also saves rule versions, whether a computer is paired, and a test client's
last reported acknowledgement and its time. The ordinary preview client sends
no applied acknowledgement. An adult can save the household time zone and
approvals connecting a computer's asserted account number to a profile. That
number alone does not prove who is signed in.

The Hub keeps a parent access key and records used to check invitations, device
tokens, setup codes and parent sessions. The parent key is retrievable; those
other secrets are stored as digests (values used to check a secret). The Hub also
keeps expiry and approval/version information. These are sensitive records.
They are stored in a private local SQLite database, not an encrypted production
backup system. Someone with administrator or Docker access can reach the data.

The preview client keeps its device token, local connection port, downloaded
rules and last successful sync time together in a plaintext file called
`state.json`, inside a private local folder. It can show old rules while the Hub
is offline. The adult's dashboard keeps its access credential in page memory,
not browser local storage. Locking or closing that page does not revoke the
server credential or delete the database.

This preview uses local HTTP and is intended only for a trusted test computer.
It does not provide safe phone/LAN onboarding. No cloud account is required by
this preview; that does not guarantee that an operator's backups or copied files
stay local. Adults must keep databases, backups, client files and printed rule
output private and out of logs, issues and shared folders.

## What it does not collect or promise today

The current preview does not measure your real activity, upload daily usage,
process real extra-time requests or grant extra time. The timer and request
experiments use made-up data. They are not a live report about you. OmaNest's
design excludes keystrokes, screenshots of activity and full browsing histories;
none is collected by this preview's described data paths. This statement is about
OmaNest, not other programs on the computer.

There is **no automatic 30-day deletion**, report export or scoped deletion feature
in the preview. Saved settings remain until the test operator removes the
appropriate stored data. Revoking a device does not remove its already-downloaded
data. A later denied policy fetch removes that client's saved token and snapshot,
but cannot erase backups or other copies. Stopping the Hub preserves its database.
Deleting a file is not a promise of secure erasure from backups or storage media.

## What is planned for Release 1

The plan is to keep only necessary daily usage totals, minimal requests and device
health on the Hub and managed computers. A's time on the shared computer and A's
time on the laptop would be separate. Children should be able to see the rules
and understand what is saved. The default history target is **30 days**, with
parent-authorized export and deletion. These features are **not implemented**.

A proposed design would export daily totals and minimal request outcomes, remove
report and retry copies (including queued copies when a computer reconnects), and
prevent deleted reports from returning. It proposes keeping small deletion markers
without report contents until their dates leave the retention window. It would
exclude reports from future backups. Trusted-clock, offline, restore and deletion
checks still need implementation and testing; old backups and previous exports
cannot be erased retroactively by that plan. There is no guaranteed deletion date
while the proposed clock checks are unresolved.

If you have a question, ask the adult who manages the test what they entered,
where copies exist and what they can actually remove. They should explain what
remains and why, without promising a button that does not exist. You do not need
to send anyone passwords, pictures of your screen or browsing history to ask.

## Source note for adult reviewers

This draft describes client `2d74a519c5ec0c0b200ac97a115394fae5a9371d` and Hub
`2a95eeec9d0f6aea6600b079b1611fd60861c2a5`, audited 2027-01-01. Current storage:
[Hub source](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/hub.go),
[Hub README](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/README.md),
[dashboard source](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/web/app.js)
and [client storage](https://github.com/oma-nest/omanest-client/blob/2d74a519c5ec0c0b200ac97a115394fae5a9371d/crates/omanest-agent/src/lib.rs).
Future lifecycle: [PLAN §7](../PLAN.md#7-privacy-security-and-recovery) and
[#245 proposal](https://github.com/oma-nest/omanest-server/blob/2a95eeec9d0f6aea6600b079b1611fd60861c2a5/docs/local-reporting-245.md).
Its model has no retention bounds, persistence, export or purge; expired request
IDs remain in memory. This notice is a review draft, not a legal compliance or
deployment claim. See the [parent guide](parent-guide-248.md) and
[evidence matrix](release-evidence-matrix-248.md). MIT licensed.
