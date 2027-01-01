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

Keep family data on the home server and managed devices. Collect only the usage totals and operational events needed for controls. Do not collect keystrokes, screenshots or full browsing history. Never post real child data, device credentials or enrollment files in a bug report.

OmaNest is an independent project, not an official Omarchy component.

## License

[MIT](LICENSE) © 2026 OmaNest contributors.
