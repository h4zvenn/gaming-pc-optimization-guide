# Gaming Studio — development preview

Run from the repository root with Python 3.10 or later:

```powershell
python studio/server.py
```

Open http://127.0.0.1:8790 in a browser. Select EN or RU articles, edit Markdown sections, reorder, add or remove a section, inspect the combined Markdown and save locally. YAML front matter and permalinks are read-only. Review changes with `git diff` and use the existing Jekyll build and pull-request workflow. No automatic publication, command execution or Git writes.

The server binds to loopback only; do not expose it through a proxy or LAN. Use one editor instance and avoid simultaneous external edits. A revision check detects changes made before save; it is not a cross-process locking protocol. The Markdown preview is source text, not the rendered public site. Section editing is not a rich-text editor. Existing articles are retained without migration.

## Gaming 2.0 roadmap

- Inventory EN/RU content, duplicate topics and source verification dates.
- Define taxonomy: Start, BIOS & Hardware, Windows, Graphics, Display, Gaming Gear (Mouse, Keyboard, Audio, Controllers), Network, Games, Troubleshooting, Benchmarks, Tools and Knowledge Base.
- Keep existing permalinks during navigation migration.
- Add structured setting, warning, evidence, benchmark and rollback blocks after lossless migration tests.
- Add rendered Jekyll preview, navigation editing, translations and review workflow.
- Audit game-specific claims against current primary sources; do not mark unverified advice as verified.

Run the initial storage regressions with `python -m unittest discover -s studio/tests -v` and syntax-check the UI with `node --check studio/app.js`.
