# Saswat Dutta

Most failures stay invisible until someone has to debug them at 2am. I build the tools that make failure legible: delivery that survives restarts, jobs that explain themselves, and systems you can actually watch.

**Currently building:** [floor](https://github.com/saswatdutta1310/floor) — a local-first coding agent that runs a task against your repo, verifies it with your check command, and prints a Run Card and PR receipt, with a diff coach that explains the change in English or Hindi.

**Problems I kept hitting → what I built**

| Problem | Tool |
| --- | --- |
| Webhooks disappear on deploy and nobody knows which endpoint failed | **[HookRelay](https://github.com/saswatdutta1310/HookRelay)** — durable delivery, SSRF guards, Standard Webhooks signing, dead-letter replay |
| A cron job dies and the alert says nothing useful | **[Job-Beat](https://github.com/saswatdutta1310/Job-Beat)** — captures the failure window and diagnoses it |
| Need to break a network or test a sandbox on a real Linux box | **[Aeiges.net](https://github.com/saswatdutta1310/Aeiges.net)** — telemetry agent, chaos proxy and sandboxes behind a Go control plane; browser demo on simulated nodes |
| "What's listening on this port, and can I kill it?" | **[portwatch](https://github.com/saswatdutta1310/portwatch)** — a TUI for listening ports and the processes behind them |
| "Undo my last change" without rewriting git history | **[rewind](https://github.com/saswatdutta1310/rewind)** — snapshots and restore, git history untouched |
| An experiment that looks like a win but isn't | **[toggletruth](https://github.com/saswatdutta1310/toggletruth)** — recomputes the statistics from your own Flagsmith data |

Interface work is part of the build, not a final pass — console layouts, TUI keymaps and empty states get the same attention as the backend. All six are MIT; the newer ones have CI.

**Earlier**

Civic infrastructure (AegisRoad, Nagrik Samadhan, Sahayak), a cross-border payments prototype built on escrow and ZK identity (Gigly), and agent-skill and OSS harness work (Anti-Skills, AutoOSS).

**Elsewhere**

[Portfolio](http://saswatdutta.tech/) · [LinkedIn](https://www.linkedin.com/in/saswat-dutta-9a9588395) · [X](https://x.com/dutta_saswat19) · [Email](mailto:saswatdutta1310@gmail.com)

<!-- contributions:start -->
**10 merged pull requests**

- [#5481 docs: document canonical instrumentation name in contributing guide](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5481) · open-telemetry/opentelemetry-python-contrib
- [#880 Add Telugu vocalic LL (U+0C61) to te-transliteration](https://github.com/wikimedia/jquery.ime/pull/880) · wikimedia/jquery.ime
- [#3282 docs: point OTEP references at opentelemetry-specification](https://github.com/open-telemetry/opentelemetry-java-contrib/pull/3282) · open-telemetry/opentelemetry-java-contrib
- [#6049 docs: point OTEP references at the current specifications](https://github.com/open-telemetry/opentelemetry-python/pull/6049) · open-telemetry/opentelemetry-python
- [#17 fix(card): warm pinned variants under the key the card route reads](https://github.com/LangerSword/gitone/pull/17) · LangerSword/gitone
- [#39 feat: standardize UI Design System (Issue #20)](https://github.com/ankitmodanwall/TravelSync-Platform-/pull/39) · ankitmodanwall/TravelSync-Platform-
- [#38 feat: Add Animated UI with Framer Motion (Fixes #24)](https://github.com/ankitmodanwall/TravelSync-Platform-/pull/38) · ankitmodanwall/TravelSync-Platform-
- [#380 feat: add keyboard shortcuts (F=flip, R=resign, D=draw) - closes #272](https://github.com/Checkora/Checkora/pull/380) · Checkora/Checkora
- [#28 feat: Enhancement of Trip Creation Form](https://github.com/ankitmodanwall/TravelSync-Platform-/pull/28) · ankitmodanwall/TravelSync-Platform-
- [#162 fix(engine): fix castling rook undo corruption in deep search (#90)](https://github.com/Checkora/Checkora/pull/162) · Checkora/Checkora

<!-- contributions:end -->

<div align="center">

![github contribution grid snake animation](https://raw.githubusercontent.com/saswatdutta1310/saswatdutta1310/output/github-snake.svg)

</div>
