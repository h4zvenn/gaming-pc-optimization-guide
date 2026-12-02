---
nav_order: 22
layout: doc
title: "Ping, jitter and packet loss"
description: "Separate network latency, packet loss, and Wi-Fi problems from PC performance problems, then test one change at a time."
lang: en
translation_key: network-and-wifi
permalink: /docs/network/ping-wifi/
redirect_from:
  - /docs/20-network-and-wifi.html
---

## Is it lag or low FPS?

If the picture freezes or looks choppy but the game server responds normally, check PC performance. If your character jumps backward, shots register late or you disconnect while FPS stays steady, check the network.

## A quick home network test

Pause downloads on your PC and other devices if possible. Test a match with an Ethernet cable instead of Wi-Fi. Open the game's network statistics and compare ping and packet loss.

For a basic connection check, open Terminal and run:

```powershell
ping 1.1.1.1 -n 20
```

This tests a public host, not your game server. A failed ping can also mean the host blocks ICMP. If the game alone has high ping, check its selected region and server status.

## Identify the problem

| Symptom | Likely direction |
| --- | --- |
| FPS drops or frame-time spikes | PC or game rendering |
| Rubber-banding, delayed server response | Network or server |
| Ping fluctuates during uploads | Local congestion / queueing |
| Connection drops on Wi-Fi | Signal, interference or adapter |

## Check in order

1. Enable the game's RTT, jitter and packet-loss statistics if available.
2. Pause downloads, cloud sync and uploads; compare again.
3. Test Ethernet against Wi-Fi. On Wi-Fi, try a less congested supported band and move closer to the router.
4. Ping your router and a reliable external host to distinguish local from upstream problems. A host ping is not a measurement of the game server.
5. Compare the same server region and time of day. Contact the ISP or game support if the problem persists.

DNS changes generally do not reduce latency to an already connected game server. Avoid registry network packs, arbitrary MTU values and unsupported TCP tweaks.
