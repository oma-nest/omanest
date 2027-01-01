# Release 1 stop-ship checklist — #248

**Current decision: NO-GO. Every runtime acceptance gate is UNRUN.** This review
does not authorize a pilot, VM, privileged action, network change, build, signing,
release or deployment. The [evidence matrix](release-evidence-matrix-248.md)
records exact audited main commits and source links. Historical PASS tests are
not release acceptance; some passing counterexample tests establish product FAIL.

All gates below block release. Closure requires separately authorized observations
on each selected pinned combination, sanitized receipts and independent human
review. For both computers, record shared/A, shared/B and laptop/A separately;
B must be absent from laptop assignments. Check the independent parent after
every disruptive case. Missing implementation, missing evidence, N/A without an
approved scope reason, or failed cleanup keeps NO-GO. None of the three controls
can be waived on either machine. Follow [#247 consent/stop rules](pilot-gate-protocol-247.md).

| ID | Gate / required observation | Status | Receipt | Current blocker | Follow-on slice |
| --- | --- | --- | --- | --- | --- |
| S01 | Sibling/account isolation: A→B→A login, private files both directions, non-admin checks, UID reuse/missing policy denial; parent usable | UNRUN | ABSENT | Hub asserts UIDs; probes are not integrated authenticated login or safe account provisioning | F01; [M01](pilot-acceptance-matrix-247.md) |
| S02 | Screen time on shared and laptop: active-only charging, idle/lock/sleep exclusions, expiry preserving work, per-device scope, pause/window/bedtime/grant interactions | UNRUN | ABSENT | #241 is a test-only model with caller inputs; no protected live counters/session enforcement | F02; M02–M03/M08–M12 |
| S03 | Apps on shared and laptop: launcher, direct binary, file handler, allowed-app child launch, interpreter and replacement paths; B/parent unchanged | UNRUN | ABSENT | #242 shows launcher-only bypasses; no supported mediated catalog/runtime | F03; M04 |
| S04 | Websites on shared and laptop: real managed browser plus alternate browser/webview, redirects/subdomains/profiles/helpers with reachable controls; B/parent unchanged | UNRUN | ABSENT | #238 delivers desired approved-only rules; #243 is a synthetic route model, no browser enforcement or blocked-sites adapter | F03; M05 |
| S05 | Trusted identity/time and offline continuity: protected account incarnation and provenance, reboot/replay/clock rollback/DST, no reset allowance, UI closure cannot disable controls | UNRUN | ABSENT | Separate verifier/probes are disconnected; durable freshness and trusted clock/session inputs unproven | F01/F02; M10–M12 |
| S06 | Parent auth, pairing and phone LAN/VPN: trust before credentials, phrase approval, unique device keys, expiry/replay/revocation, honest Pending and observed application | UNRUN | ABSENT | HTTP preview only; default-off TLS library and test handlers provide no production bootstrap or certificate lifecycle | F04; M06–M07/M13 |
| S07 | Backup/restore and independent parent recovery on both computers: clean-host inspection under new trust, offline local recovery without Hub/phone/UI, preserved files/settings | UNRUN | ABSENT | Old DB restores revive revoked trust; encrypted synthetic staging is not recovery; no parent-only restore/uninstall | F05; M14/L04–L06 |
| S08 | Distribution/signing: pinned host/image/client matrix, provenance and separate key custody, mismatch/replay denial, fresh/existing install, upgrade/rollback/restore/uninstall including interruptions | UNRUN | ABSENT | #246 validates assumed plans only; no signed package, installer, supported transitions or tested emulation | F06; L01–L07 |
| S09 | Credentials/log leaks: sanitized stdout/stderr/errors, HTTP/log/CI/build artifacts and backup metadata; secrets excluded from bundles except one-use invitation; compromise rotation | UNRUN | ABSENT | No end-to-end release leakage review, key-rotation or complete custody flow; plaintext DB/cache/backup remain sensitive | F04/F05/F06; M13/M15 |
| S10 | Privacy, usage and requests: authenticated scope, exact-once reconnect, 30-day lifecycle, export/deletion/replay/restore, minimal UI reports and scoped grants | UNRUN | ABSENT | #245 model lacks production ingestion, persistence, retention/export/deletion and grant contract | F07; M08–M10 |
| S11 | Documentation and cleanup: truthful Ready/support/privacy claims, all selected combinations evidenced, residual resources accounted for, preserved baseline and reviewed release notes | UNRUN | ABSENT | Runtime receipts absent; parent/child docs are drafts, no release notes for a verified candidate | F08; M15 |

## Cross-repository follow-on slices — proposals, not authorization

| ID | Repository coordination | Small next deliverable and closure evidence |
| --- | --- | --- |
| F01 | Client + Hub; project criteria | Specify protected account/login/lifecycle authority and adapter to approved policy, including incarnation and invalidation; then separately test real shared/dedicated isolation and parent access. Do not promote unsigned cache or asserted UID to authority. |
| F02 | Client + Hub; project contract | Settle trusted time, idle threshold, suspect-clock recovery, protected counters and schedule/grant composition; version any required contract with migration examples in both implementations. Later observe expiry/reboot/offline behavior, not caller-supplied model inputs. |
| F03 | Client; Hub/project rule contract | Choose mediated app catalog and supported managed-browser boundary; specify hostname/subdomain/redirect and blocked-sites semantics. Test actual bypass vectors and sibling isolation before claiming either control. |
| F04 | Hub + client; project enrollment guide | Define production parent authentication, phone trust onboarding, device key/cert issuance, revocation/rotation and pairing approval. Integrate reviewed transport before any separately authorized LAN/VPN test. |
| F05 | Hub + client; project recovery guide | Implement isolated data-only recovery with explicit re-claim/new trust, then offline parent recovery and resource ownership on both computers. Preserve current rollback counterexample evidence; add actual rejection/recovery receipts without pretending old data is current. |
| F06 | Client packaging + Hub isolated builder; project matrix | Select immutable Arch/toolchain/package pins and separate signing custody; produce reviewed lifecycle design first. Later test independent builds, Apple silicon emulation, artifact verification and each install/upgrade/rollback/uninstall route. No key in dashboard/builder or host Docker socket. |
| F07 | Hub reporting + client queue; project versioned contract | Define authenticated bounded ingestion, trusted capture/time, durable deduplication, retention/export/deletion including offline copies/restores, and a separate desired-grant contract. #245's one-hour fixture expiry is not adopted by this draft. |
| F08 | Project + both implementations | Resolve PLAN §9 open choices through coordinated review; narrow supported combinations explicitly, then publish receipts and revise guides/release notes for the exact candidate. #248 itself makes no PLAN change. |

## Release decision record

Decision date: 2027-01-01. Decision: **NO-GO**, documentation review only.
Runtime evidence: ABSENT for H01–H08, L01–L07 and S01–S11. Gate closure reviewer
and future authorization: UNSET. Source inspection and local mechanical checks can pass
without changing this decision. #247 C1–C7 remain unresolved; M01–M15 remain
UNRUN. No household use is authorized by this checklist or by a future synthetic
rehearsal pass. MIT licensing and existing wire formats remain unchanged.
