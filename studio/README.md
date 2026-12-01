# Gaming Studio — 2.0.0-beta.1

Run from the repository root with Python 3.10 or later:

```powershell
python studio/server.py
```

Open `http://127.0.0.1:8790` in a browser. Select EN or RU articles, edit Markdown sections, reorder, add or remove a section, inspect the combined Markdown and save locally. YAML front matter and permalinks are read-only. Review changes with `git diff` and use the existing Jekyll build and pull-request workflow. No automatic publication, command execution or Git writes.

The server binds to loopback only; do not expose it through a proxy or LAN. Use one editor instance and avoid simultaneous external edits. A revision check detects changes made before save; it is not a cross-process locking protocol. The Markdown preview is source text, not the rendered public site. New blocks have dedicated forms for text, heading, settings, warnings, code, tables and images. Drag handles and keyboard-accessible arrow buttons reorder blocks. Existing Markdown is kept as raw sections. Structured blocks saved in this browser are cached by article revision in localStorage. If the Markdown changes externally, the browser cache is missing or full, or a different browser is used, Studio falls back to Markdown sections without overwriting content. Markdown remains the source of truth. The media library stores PNG, JPEG and WebP by content hash, up to 5 MiB; image signatures are checked, not fully decoded. Uploads are saved immediately and may remain unreferenced if the article is discarded. Review media and Git diff before publication. Existing articles are retained without migration.

## Page and navigation management

Create new English or Russian articles using a unique slug. The editor assigns a stable permalink and translation key; using the same slug in the other language creates its counterpart. Edit guide navigation categories, labels and ordering separately. Existing routes and articles are never deleted or renamed by these controls. Review new files and menu edits using Git before publishing. The top-level site menu and home page are not editable yet.

## Gaming 2.0 roadmap

- Inventory EN/RU content, duplicate topics and source verification dates.
- Define taxonomy: Start, BIOS & Hardware, Windows, Graphics, Display, Gaming Gear (Mouse, Keyboard, Audio, Controllers), Network, Games, Troubleshooting, Benchmarks, Tools and Knowledge Base.
- Keep existing permalinks during navigation migration.
- Add structured setting, warning, evidence, benchmark and rollback blocks after lossless migration tests.
- Add rendered Jekyll preview, navigation editing, translations and review workflow.
- Audit game-specific claims against current primary sources; do not mark unverified advice as verified.

Run storage regressions with `python -m unittest discover -s studio/tests -v`, block tests with `node studio/tests/test_blocks.cjs` and syntax-check the UI with `node --check studio/app.js`.
