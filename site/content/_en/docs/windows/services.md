---
nav_order: 10
layout: doc
title: "Windows services"
description: "Review third-party services safely, avoid mass service disabling, and preserve Windows security and rollback options."
lang: en
translation_key: services-and-security
permalink: /docs/windows/services/
redirect_from:
  - /docs/08-services-and-security.html
---

## Leave system services alone

Idle services usually are not the cause of poor gaming performance. Keep Windows Update, Defender, firewall, networking, audio, Plug and Play and installation services at their supported defaults.

## Investigate a busy service

1. In Task Manager, identify the process consuming resources.
2. Open its details and identify the associated service or application.
3. Update, repair or uninstall the owning third-party application if unnecessary.
4. If the vendor documents a service setting, record its original startup type before changing it.

Avoid mass service-disable lists, debloat scripts and changes to service permissions. A service that starts on demand is not automatically a problem.

[Background applications]({{ '/docs/windows/background-apps/' | relative_url }}) · [Security]({{ '/docs/windows/security/' | relative_url }})
