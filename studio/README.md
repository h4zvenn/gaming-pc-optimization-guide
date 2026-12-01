# Gaming Studio — 2.0.0 release candidate

This is a candidate pending CI and Windows browser acceptance, not a stable release.

## Start

Requires Python 3.10 or later. Node is needed for editor tests; Ruby and Bundler are needed for the real Jekyll preview.

```powershell
python studio/server.py
```

Open `http://127.0.0.1:8790`. Use a separate terminal for the public-site preview:

```powershell
bundle install
.\studio\Start-Preview.ps1
```

The preview opens from the Studio sidebar; Jekyll rebuilds saved source files. It does not preview unsaved blocks. Keep both services on loopback. Do not expose them on a network or through a proxy.

## Editor scope

- Existing EN/RU Markdown, page creation, section ordering and guide navigation.
- Dedicated forms for text, heading, settings, warnings, code, tables and images.
- Revision-bound block cache in the ignored local directory `.studio-cache/`; Markdown remains authoritative. Old browser cache is a fallback. External edits invalidate cached blocks.
- Media uploads are stored immediately by content hash, up to 5 MiB. Signatures are checked, not fully decoded. Review unused images before committing.
- Edit existing home-page text and labels in both languages; the layout, route fields and row counts stay fixed.
- Read-only Git status, tracked site diff and recent history. Untracked files must be reviewed separately.
- Inventory reports metadata and review requirements; it does not fact-check recommendations.

Existing Markdown sections are retained as source, not automatically converted to rich text. YAML front matter, existing page URLs and article deletion are not editable. Use one editor instance and avoid simultaneous external edits.

## Review and publish

```powershell
.\studio\Verify.ps1
```

Review the Git diff and new files. Stage only reviewed content and images on a dedicated branch, commit and open a pull request. Require CI and human review before merging to main. Pages deployment uses the existing workflow. After the Studio PR is merged, create a dedicated `content/` branch from current main, stage and commit reviewed files, then use `./studio/Publish-Content.ps1 -Title 'Update guides'`. The helper requires a clean working tree, runs verification and asks for explicit confirmation before pushing the current content branch and opening a draft PR. It does not merge or deploy. Studio itself does not execute publishing commands.

## Acceptance

- Open existing EN and RU articles and verify unchanged content round-trips.
- Create a synthetic article, edit a table and an image, save, reopen after restarting Studio, and confirm the visual forms return.
- Change source externally and confirm stale edits are rejected.
- Edit menu labels and home copy, run Jekyll preview and inspect desktop and mobile layouts.
- Inspect Git diff and untracked files; never publish test content.
- Confirm new Display and Gaming Gear pages and old permalinks.
- Check every technical claim against current primary documentation before marking reviewed.

The 92 legacy Markdown files have not been comprehensively fact-checked. New introductory guides are not hardware benchmarks. No production publication is part of this candidate.
