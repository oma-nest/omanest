# OmaNest

[Full OmaNest plan](PLAN.md) · Release 1 scope, architecture, rollout and acceptance tests.

Self-hosted parental controls for Omarchy, for both shared family computers and personal laptops.

**Status: design and feasibility testing.** There is no installer or working enforcement yet. Do not rely on OmaNest to protect a child session.

## Start here

- **omanest** (here): scope, policy examples and cross-component acceptance tests.
- **omanest-server**: OmaNest Hub, the parent dashboard, device enrollment and client builds.
- **omanest-client**: the Omarchy agent, Guided and Standard desktops, and status bar integration.

One installation per computer. Each child has their own authenticated, non-admin Linux account. The parent maps those accounts to profiles. Changing a layout does not grant permissions.

## First release criteria

1. Manage a shared machine and a dedicated laptop from a browser on the LAN or VPN.
2. Enforce screen time, approved applications and website rules per child. Do not rely on hiding icons or on the desktop plugin to enforce access.
3. Keep enforcing verified rules offline. Show pending changes until the affected client acknowledges them.
4. Provide a Docker setup for Windows, macOS and Linux with personalized enrollment bundles and optional isolated client builds.
5. Restore the original setup without losing child files. Keep an offline recovery route for the parent.

## First experiment

Run the [Stage-0 Docker harness](tests/stage0-docker/README.md) first. It builds the Hub and client from explicit local checkouts and tests enrollment, policy scope, private account state, offline fixture recovery and reconnects in two isolated containers. The [shared-computer test plan](docs/shared-computer.md) remains the target behavior, not something container tests prove: GUI login isolation, per-user desktop enforcement and production recovery are still unimplemented or unverified. The [example policy](examples/shared-device.json) contains only fictional identifiers and reserved example domains; it is a design fixture, not an installable configuration.

## Pilot review gate

The [Fizzy #247 synthetic household protocol](docs/pilot-gate-protocol-247.md)
and [acceptance matrix](docs/pilot-acceptance-matrix-247.md) are
**HUMAN-REVIEW-ONLY — NO-GO; all runtime rows UNRUN**. They describe the evidence,
consent, safety and recovery prerequisites for a future separately authorized
synthetic rehearsal with a shared computer, laptop and parent phone. Preview or
Docker success does not authorize a household pilot or prove enforcement.

## Privacy

Release 1's privacy target is to keep family data on the home server and managed
devices and collect only necessary totals, requests and device health. The preview
does not collect live usage or implement the planned 30-day retention, export or
deletion workflow. See the notice below for current storage details. Never collect
keystrokes, screenshots or full browsing history, or post real child data, device
credentials or enrollment files in a bug report.

## Release 1 documentation review

Fizzy #248 is **review-only · NO-GO**, with no supported release combination:

- [Evidence and compatibility matrix](docs/release-evidence-matrix-248.md): pinned upstream source audit, historical receipts, unrun lifecycle paths and local checks.
- [Parent guide and troubleshooting draft](docs/parent-guide-248.md): preview limits, future prerequisites, offline recovery and safe stop.
- [Child-facing privacy notice draft](docs/child-privacy-notice-248.md): what the preview stores and what remains planned.
- [Release stop-ship checklist](docs/release-stop-ship-248.md): blocking gates and cross-repository follow-on slices.

These documents do not authorize installation, a pilot, signing or release.

OmaNest is an independent project, not an official Omarchy component.

## License

[MIT](LICENSE) © 2026 OmaNest contributors.
