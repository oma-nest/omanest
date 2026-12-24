# Phase 0: two siblings on one computer

**Not run yet.** Use a disposable Omarchy VM or spare machine with a recoverable snapshot. Keep a separate parent account and verify offline administrator access before enabling any restrictions.

Use `examples/shared-device.json` as the target state. Map two test accounts to the listed profiles. Use a local test web server for the example domains. The app names are logical identifiers, not arbitrary commands.

| Test | Expected result |
| --- | --- |
| Sign in as A and use drawing for five active minutes | A can draw and open the school site. Time is deducted only from A. |
| Launch the blocked game directly and via a file | A cannot run the game through either path. |
| Open the games site, including from another app | A is denied. Do not claim website enforcement if another allowed client bypasses it. |
| Sign out of A and sign in as B | B can launch the game and visit its site. B starts with a separate time budget. A’s private files are inaccessible. |
| Return to A, close the bar and disconnect the network | A retains the original rules and remaining minutes. Stopping the UI does not disable enforcement. |
| Exhaust A’s budget, reboot offline, then log in as B | A remains restricted. B can still sign in and use B’s allowance. |
| Send a pause while offline, then supersede it with resume | The dashboard marks changes pending. On reconnect only the current desired state applies. |
| Enter parent recovery with the server offline | Parent can restore prior settings without deleting either child's files. |

Record the OS version, policy revision, expected and actual outcome, and sanitized evidence per row. Stop if parental recovery fails. Repeat with just A assigned on a second, dedicated device before treating the design as viable.
