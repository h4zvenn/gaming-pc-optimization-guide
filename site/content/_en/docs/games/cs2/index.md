---
nav_order: 101
layout: doc
title: "Counter-Strike 2"
description: "Counter-Strike 2 settings, latency, FPS caps, configuration, and testing guidance."
lang: en
translation_key: game-cs2
permalink: /docs/games/cs2/
redirect_from:
  - /docs/games/cs2.html
---
> Complete guide for improving Counter-Strike 2 performance on Source 2: reduce stutter, improve frame-time consistency, and establish a stable FPS floor. Test every change on your own system.

<a id="trust-factor"></a>

**More on CS2** · [Trust Factor]({{ '/docs/games/cs2/trust-factor/' | relative_url }}) · [Config setup and rollback]({{ '/docs/games/cs2/config/' | relative_url }})

## Applicability

| Item | Value |
| --- | --- |
| Game | Counter-Strike 2 |
| Platform | Steam |
| Engine | Source 2 |
| APIs | DirectX 11 and Vulkan |
| Anti-cheat | VAC |
| Status | Needs verification per game patch |

## Before tuning

Complete the general preparation flow first:

1. [Before You Start]({{ '/docs/start/prepare/' | relative_url }})
2. [Find the Bottleneck]({{ '/docs/start/bottleneck/' | relative_url }})
3. [BIOS & Hardware]({{ '/docs/hardware/bios-memory/' | relative_url }})
4. [Drivers & Updates]({{ '/docs/windows/drivers/' | relative_url }})
5. [Windows 11 Gaming Settings]({{ '/docs/windows/windows-11/' | relative_url }})
6. [GPU Settings]({{ '/docs/graphics/gpu-settings/' | relative_url }})
7. [Background Apps]({{ '/docs/windows/background-apps/' | relative_url }})
8. [Temperatures & Stability]({{ '/docs/hardware/temperatures/' | relative_url }})

Do not change CS2 settings until the system is stable and the monitor refresh rate, drivers, temperatures, and background load are checked.

---

## Compatibility

- VAC can flag unauthorized third-party software that interacts with the game process.
- Do not modify core game files or use unapproved external tools.
- Avoid third-party overlays during troubleshooting, especially Discord Overlay, Xbox Game Bar, NVIDIA Overlay, and RTSS.
- If you use `-allow_third_party_software`, understand that it can affect Trust Factor and is not required for normal optimization.

Use the renderer selected by the current game client by default. Test another available renderer only for a specific compatibility or performance reason; shader compilation and stutter behavior can differ between systems and patches.

---

## Graphics settings

Graphics settings affect FPS, visual clarity, and model visibility. Start with a stable baseline, then change one setting at a time.

| Setting | Recommended start | Why |
| --- | --- | --- |
| Resolution | Native resolution | Best clarity; lower only if you need more FPS |
| Display mode | Fullscreen | Usually the most predictable presentation mode |
| Boost Player Contrast | Enabled | Can improve player-model visibility |
| Wait for V-Sync | Disabled | Avoids added latency; use VRR separately if supported |
| Multisampling Anti-Aliasing | 2x MSAA to start | Balance between edge quality and GPU cost |
| Global Shadow Quality | High | Shadows can provide useful gameplay information |
| Model / Texture Detail | Medium | Reasonable VRAM and visual-quality balance |
| Shader Detail | Low | Reduces GPU load with limited competitive impact |
| Particle Detail | Low | Reduces CPU and GPU load from effects |
| Ambient Occlusion | Disabled | Saves GPU resources |
| FidelityFX Super Resolution | Disabled | Use native rendering unless you need more FPS |
| NVIDIA Reflex | Enabled + Boost, if supported | Can reduce system latency on supported NVIDIA GPUs |

If FPS is low, reduce settings in this order:

1. Shader Detail
2. Particle Detail
3. Ambient Occlusion
4. MSAA
5. Shadow Quality

Keep Shadow Quality higher if you rely on shadow information, but test the FPS cost in your usual maps.

---

## FPS cap and latency

Use the in-game FPS limiter before external limiters.

A high ceiling such as `fps_max 400` is a common CS2 starting point because it usually does not restrict performance on modern hardware:

```text
fps_max 400
```

If frame delivery is unstable, test a cap near a sustainable FPS level instead of leaving it unlimited. The best cap depends on your CPU, GPU, monitor, and the map.

For NVIDIA GPUs that support Reflex:

- Enable Reflex in-game.
- Test both `On` and `On + Boost`.
- Do not force NVIDIA Low Latency Mode globally at the same time.

For VRR monitors:

- Enable G-SYNC or FreeSync in the GPU control panel and monitor OSD.
- Keep in-game V-Sync disabled unless you need to tune VRR behavior for a specific monitor.
- Use an FPS cap within the VRR range if frame pacing is inconsistent.

---

## Launch options

Config location:

```text
...\steamapps\common\Counter-Strike 2\game\csgo\cfg\
```

Common launch options:

| Option | Purpose | Recommendation |
| --- | --- | --- |
| `-novid` | Skips the intro video | Safe |
| `-nojoy` | Disables joystick input polling | Optional |
| `-high` | Requests high process priority | Test only; not universally beneficial |
| `-threads <N>` | Forces a thread count | Avoid unless you have a specific reason |

Do not copy a full launch-options string from a video or forum post. Add one option at a time and test it.

---

## Network settings

CS2 handles most network behavior automatically. Do not copy old CS:GO network commands without understanding them.

If you experience packet loss or high ping:

1. Pause downloads, cloud sync, torrents, and streaming.
2. Use Ethernet if possible.
3. Restart the router if the issue is local.
4. Test another server region.
5. Measure latency to the server region you actually play on.

See [PowerShell Diagnostics]({{ '/docs/utilities/powershell-diagnostics/#network' | relative_url }}) for basic connectivity checks.

---

## Common issues

| Symptom | First check |
| --- | --- |
| Low FPS with GPU busy time at 95–99% | Reduce shader, particle, MSAA, or shadow settings |
| Low FPS with one CPU core saturated | Close background apps and reduce CPU-heavy settings |
| Stutter on new maps | Allow shader compilation, verify game files, use an SSD |
| Sluggish mouse or high latency | Enable Reflex, disable V-Sync, remove overlays |
| Packet loss or high ping | Check downloads, Ethernet, router, ISP, and server region |
| Crash on launch or VAC error | Verify game files in Steam and remove unapproved third-party software |

Source 2 compiles shaders dynamically during early gameplay. After a GPU driver update or major setting change, play a complete practice or Deathmatch session before benchmarking.

---

## Benchmark scenario

Use one repeatable scenario for every test.

| Item | Recommendation |
| --- | --- |
| Scene | Aim Botz workshop map or a recorded competitive demo |
| Warm-up | 5 minutes |
| Runs | At least 3 |
| Metrics | Average FPS, 1% lows, 0.1% lows, frame times |
| Tools | CapFrameX, PresentMon, or HWiNFO |
| Controls | Same resolution, settings, driver, overlays, and background load |

See [Benchmark Templates]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }}) for the full protocol.

---

## Rollback

1. Remove or rename `autoexec.cfg`.
2. Remove custom Steam launch options.
3. Return changed in-game settings to their previous values.
4. If issues began after a driver update, roll back to the previous stable driver before considering a clean installation.
5. Reboot and repeat the benchmark scenario.

---

## Verification

Record the game version and test date. Use the same map or demo, resolution, settings, driver, overlays, and background load for at least three runs. Compare FPS, 1% lows, frame times, temperatures, and stability; do not treat unverified launch options or old CS:GO commands as recommendations.

The settings above are cautious starting points, not patch-certified results. Confirm current menu options and official compatibility guidance before applying patch-sensitive recommendations.

---

## Related guides

- [Game Guides]({{ '/docs/games/' | relative_url }})
- [Benchmark Templates]({{ '/docs/benchmarks/benchmark-templates/' | relative_url }})
- [Troubleshooting Trees]({{ '/docs/troubleshooting/diagnose/' | relative_url }})
