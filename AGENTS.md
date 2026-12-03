# iVim repair: instructions for any coding agent

Read `HANDOFF.md` first, then `docs/BUILD.md` and `docs/WORK_LOG.md`.
This is a public fork. Keep personal notes, private configuration, credentials,
certificates, provisioning profiles, device identifiers, and backup locations out
of commits, CI artifacts, and logs. Test only synthetic documents.

Scope: restore reliable iPhone keyboard/editor layout while preserving Vim editing
behavior and custom keyboard compatibility. First prove build feasibility; then
reproduce the bug before claiming a fix. Do not replace or delete any installed
app or modify a user's documents. A future signed test app needs separate bundle,
App Group and iCloud identities. Existing upstream IDs are not release-ready.

For every meaningful change, update WORK_LOG and HANDOFF with exact commands,
results, commit/run references, blockers, and the next actionable step. Distinguish
static checks, successful compilation, simulator tests, and real-phone validation.
No claim of "fixed" solely from a compiling patch. Preserve upstream attribution.
Do not silently remove Python, Lua, terminal, netrw, or user keymaps to make a build
pass. Scope any diagnostic reduced target explicitly before treating it as an app.

Cost controls: standard public GitHub runners only; bounded jobs, short artifact
retention, no paid services, no signing credentials until unsigned feasibility is
established. Docs-only updates should not trigger macOS jobs.
