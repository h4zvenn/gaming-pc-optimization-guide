---
nav_order: 26
layout: doc
title: "Safe optimization experiments"
description: "A practical catalog of manual PC gaming changes with compatibility, risk, rollback, and repeatable validation steps."
lang: en
translation_key: safe-optimization-playbook
permalink: /docs/knowledge-base/safe-changes/
redirect_from:
  - /docs/24-safe-optimization-playbook.html
---

| Experiment | Change | Rollback |
| --- | --- | --- |
| Background load | Disable one unnecessary startup app | Re-enable it |
| Overlay stutter | Disable one overlay | Turn it back on |
| GPU limit | Lower one costly graphics setting | Restore its value |
| Unstable FPS | Try a sustainable FPS cap | Restore original cap |
| Display issues | Select known stable refresh rate | Restore previous stable mode |
| Congested connection | Pause transfers during gameplay | Resume afterward |

Record the original setting, repeat the same test and keep the change only if the result improves beyond normal variation. Use [the benchmark method]({{ '/docs/benchmarks/methodology/' | relative_url }}).

Do not treat security changes, firmware flashing, voltage changes or mass scripts as low-risk experiments.
