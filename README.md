# EARS

Curated research and control software for SOPHY's auditory system.

EARS is intentionally not a binary mirror of upstream hardware repositories. It
keeps the parts we can inspect, explain, test, and evolve:

- machine-readable research notes in `research/notes/*.json`;
- hardware profiles and provenance in `hardware/*/*.json`;
- small, documented Python control modules under `src/ears`;
- operator-facing scripts under `scripts`.

## First-pass hardware target

The initial target is the Seeed Studio reSpeaker XVF3800 USB 4-Mic Array used by
`SOPHY-AGI/EARS-XVF3800`. Opaque executables, shared libraries, firmware images,
and duplicated legacy speech-recognition code are excluded. They remain
available upstream and are recorded in the source ledger.

## Layout

```text
hardware/xvf3800/       Baseline device profile and provenance
hardware/respeaker_flex/ Flex profile, compatibility, firmware, and topology
references/sources.json  Canonical source-material link ledger
research/notes/         Timestamped JSON research records
scripts/                Small executable entry points
src/ears/               Reviewed Python control code
```

## Safety boundary

Read operations are the default. Commands that write configuration, save to
flash, clear configuration, reboot, or enter DFU must be explicit operator
actions. The Python module exposes passive status, direction-of-arrival, and
read-side inspection of selected configuration registers. It never writes those
registers.

## Quick start

```bash
python -m pip install -e .
python scripts/read_doa.py
python scripts/read_flex_routes.py
```

Linux may require an appropriate udev rule or elevated USB permissions.

## Provenance

Every imported or adapted artifact must retain its source repository, path,
revision, and license status. Stable source IDs and links live in
`references/sources.json`; hardware-specific lineage remains beside the device
profile.

## Flex compatibility

The current read-only EARS control subset is source-compatible with reSpeaker
Flex. Compatibility boundaries, firmware selection, DFU recovery, and proposed
Jetson/ESP32 topologies are recorded under `hardware/respeaker_flex/`. Firmware
images remain upstream and are never selected by version number alone. The
tracked upstream Flex baseline is v1.0.5. Six-channel USB firmware defaults to
processed L/R on channels 1-2 and four raw microphone lanes on channels 3-6,
but Flex v1.0.2+ permits channels 3-6 to be rerouted and persisted. EARS
therefore reads those routes before channel calibration.

Vendor images are a reproducible baseline, not a permanent firmware lock.
Custom EARS images should fork from a recorded upstream revision and preserve
build provenance plus transport, geometry, sample rate, channel count, and
route defaults.

## Dimensional references

Machine-readable mechanical facts live in `hardware/dimensions/registry.json`.
The companion SVGs under `hardware/dimensions/diagrams/` show only published
envelopes and acoustic coordinates. Unknown board widths, thicknesses, component
positions, and mounting-hole coordinates remain explicitly unresolved rather
than being estimated from product photographs.

## CM4 bilateral development

[EARS-WD-001 A0 fixture, capture design and bench procedure](docs/cm4/README.md).
