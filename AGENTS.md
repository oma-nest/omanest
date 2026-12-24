# omanest — contributor instructions

This is the project and contract repository. Start with `README.md`, `docs/shared-computer.md` and `examples/shared-device.json`. The Hub lives in `oma-nest/omanest-server`, the local agent in `oma-nest/omanest-client`.

- Keep examples fictional. Use `.example` domains and validate JSON with `python3 -m json.tool examples/shared-device.json`.
- Describe changes to the wire format with compatibility notes, a schema version and examples. Coordinate both implementations before removing fields.
- Test scenarios must cover separate and shared computers, offline use, and independent parent recovery. Mark unrun procedures as such.

## Working agreement

- Use a separate branch and open a pull request for every change, including documentation. Never commit or push directly to `main` or `master`. Leave merging to the maintainer.

- Inspect status and existing changes before editing. Preserve unrelated work. Keep each change small, with tests and documentation appropriate to the feature.
- Never use real child information in tests, issues, public commits or screenshots. No keylogging, screenshots of child activity or collection of full browsing histories.
- Distinguish planned behavior from verified functionality. Report the commands run, what passed and anything not checked. Keep the project MIT licensed.
