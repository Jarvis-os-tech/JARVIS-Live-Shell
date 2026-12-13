# JARVIS Live Shell — Native Widgets

Reusable Qt/QML widgets for the [JARVIS Live Shell](https://github.com/Jarvis-os-tech/JARVIS-OS). A Python controller validates a typed widget description; native Qt components render it. This repository is a widget source module, not a desktop installer, a second compositor, or a voice service.

## What's here

- `widgets/backend.py`, `view_schema.py`, and `workspace.py`: typed widget creation, validation and workspace compilation.
- `widgets/WidgetCard.qml`, `GeneratedView.qml`, and `ViewNode.qml`: native cards and composable layouts.
- `widgets/Widgets.qml` and the JavaScript models: host panel, widget state and task-event interpretation.
- `shell/WidgetCanvas.qml`, `HudModel.js`, and `style/`: widget canvas and style shared with the host.

For full integration, use a compatible JARVIS/Quickshell host in the existing Wayland session. Keep the relative directories intact. Python 3.12 or 3.13, Qt 6 (including Qt Multimedia), and Quickshell are expected in the host environment. The standalone Qt renderer smoke test does not require a compositor or Quickshell. Optional QR and existing 3D features have external dependencies; no Sculta or external 3D CLI is bundled. This repo does not change compositor, login, authentication or system package settings.

## Verify locally

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m unittest discover -s tests -v
python -m pip install PySide6==6.10.2
PYTHONPATH=. QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software python tests/native_smoke.py widget-preview.png
```

The smoke test sends a real backend-generated metric to `WidgetCard.qml`, checks that the native generated view is instantiated, and captures a nonblank Qt frame. It does not prove voice-to-widget routing or placement in a live Omarchy session. To test those, use a host session and verify creation, updating a stable widget ID, and dismissal through the host.

## CI and source delivery

GitHub Actions runs the contract tests and native Qt smoke test on Python 3.12 and 3.13. A `v*` tag runs the same tests before producing a source archive and SHA-256 checksum as run artifacts. CI does not deploy to a user's machine.

## Provenance and license

The initial source was extracted from [JARVIS-OS at `4dff362`](https://github.com/Jarvis-os-tech/JARVIS-OS/commit/4dff362a8a0ba4b30b5cd0794a2fa600ba39773a). See [LICENSE](LICENSE) for the original MIT notice.

The wider Omarchy roadmap treats complete host and voice integration as a
separate milestone. This repository is the reusable widget layer; it does not
ship the host's session ownership, service wiring, OS administration, or ISO.
