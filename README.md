<p align="center">
  <img src="site/assets/img/favicon.svg" alt="Trionix Gaming logo" width="80" height="80">
</p>

<h1 align="center">Trionix Gaming</h1>

<p align="center">Evidence-based Windows 11 optimization, diagnostics and benchmarks.</p>

<p align="center">
  <a href="https://h4zvenn.github.io/trionix-gaming/">Read the guide</a> ·
  <a href="https://discord.com/invite/U7uGQzK48F">Discord</a> ·
  <a href="https://github.com/h4zvenn/trionix-gaming/issues">Issues</a>
</p>

> **Trionix ecosystem.** Evidence-based PC gaming documentation and benchmark resources. Trionix Gaming uses the new repository and Pages path. Existing page routes are retained, but old Pages URLs may no longer resolve. Trionix Control is a related Windows diagnostics project currently in private development, not a guarantee of higher FPS. The guide remains independently usable.

**Less guesswork. More consistent gameplay.**

A practical, evidence-based approach to optimizing Windows 11 and PC gaming performance. No miracle tweaks, no universal presets — just changes you can **test, understand, and reverse**.

---

## Why this project exists

PC optimization is full of conflicting advice. A tweak that helps one setup can do nothing — or make things worse — on another.

This project is built around a simpler idea: **make informed changes and let the results decide.**

### Our workflow

The process is simple: **Measure → Diagnose → Change → Compare → Keep or revert.**

- **Evidence over hype.** Compare results instead of trusting "free FPS" claims.
- **One change at a time.** Know what actually affected performance.
- **Stability matters.** FPS alone does not tell the whole story.
- **Stay in control.** Understand how to undo a change before applying it.

> [!NOTE]
> There is no universal best configuration. Hardware, drivers, games, and personal priorities all affect the outcome.

## Repository structure

```text
trionix-gaming/
├── .github/           # CI, releases and issue templates
├── .vscode/           # Editor tasks and settings
├── scripts/           # Content structure checks
├── site/
│   ├── content/
│   │   ├── _en/       # English home, docs, games and hardware
│   │   └── _ru/       # Russian home, docs, games and hardware
│   ├── assets/       # CSS entry point, JavaScript and images
│   ├── data/         # Navigation, home copy and external links
│   ├── downloads/    # Checklists, configs and diagnostic tools
│   ├── includes/     # Shared page components
│   ├── layouts/      # Jekyll page templates
│   └── styles/       # SCSS modules
├── _config.yml       # Jekyll configuration
├── Gemfile           # Site dependencies
├── Gemfile.lock      # Locked Ruby dependencies
└── package.json      # Markdown validation
```

Edit Markdown, JSON, Liquid and SCSS directly in VS Code. No separate CMS is required. Keep existing front matter permalinks and translation keys until a tested redirect migration is ready.

## Local development

Install Ruby 3.3, Bundler, Node.js and npm. From the repository root:

```powershell
bundle install
npm install
npm run lint
bundle exec jekyll build
bundle exec ruby scripts/check-content.rb --built
bundle exec jekyll serve --host 127.0.0.1
```

Open the local preview at `http://127.0.0.1:4000/trionix-gaming/`. VS Code tasks are available for lint, build and preview. Local preview does not publish changes.

## Related links

- [GitHub profile](https://github.com/h4zvenn)
- [Web development and computer support](https://kuzmenko.vip)
- [English resume](https://github.com/h4zvenn/cv)

## Help improve the guide

Found an outdated recommendation, a broken link, or a result worth sharing? [Open an issue](https://github.com/h4zvenn/trionix-gaming/issues).

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## A note on safety

Back up important data and create a restore point before changing system settings. Avoid scripts or tweaks you do not understand. Any changes are made at your own risk.

---

Open source · [MIT License](LICENSE)
