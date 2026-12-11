# CM4 bilateral auditory design A0

Draft for [EARS-WD-001](https://chatgpt.com/space/page_4cb990d369c48191b324c1f837d78466)
and [EARS-ENG-001](https://chatgpt.com/space/page_1821788cd9a881918d76d27b15db9bbf).
Geometry is experimental and hardware evidence is OPEN. Use the WD stage
gates below and retain the parent study's V01–V13 identifiers for test logs.

## WD-01 · Physical arrangement

[Orthographic and exploded views](fixture-a0.svg) · [Geometry manifest](geometry-a0.json)

Use two removable, keyed stock array cartridges on separate X/Z faces. Adjust
the rail or spacer between cartridges to change baseline without changing face
size. Point the acoustic inlet sides outward. Route each stock FPC inward to its
own protected core on the same side. Strain-relieve each USB lead independently
and label both ends before routing to separate CM4 USB host ports. Keep the cores
accessible during trials. Check shell, vent and actuator clearance through the
approved neck sweep before proposing an installed mount.

| Dimension or constraint | A0 value | Evidence |
|---|---|---|
| Circular PCB envelope | Ø73 mm | CONFIRMED vendor nominal, actual OPEN |
| FPC | 200 mm nominal, 24-pin, 0.5 mm pitch | CONFIRMED vendor nominal, orientation and bend clearance OPEN |
| Inlet pitch | 44 mm adjacent, 62.23 mm diagonal | EXPERIMENTAL square model, diagonal CALCULATED |
| Centroid separation | 120 / 135 / 150 mm | EXPERIMENTAL |
| Face span in X and Z | ≥73 mm to cover PCB, extra support margin OPEN | CALCULATED geometric minimum |
| Equal block depth at nominal B | 67.5 mm if flush, zero seam | CALCULATED, independent of face span |
| Fasteners, standoffs, core envelope, shell and cable clearance | OPEN | Measure assembled kit and approved head envelope |

## WD-02–04 · Discovery, channel registration and acquisition

```mermaid
flowchart TD
  L["Left array and XVF3800"] --> LP["Left ALSA worker"]
  R["Right array and XVF3800"] --> RP["Right ALSA worker"]
  L --> LT["Left USB telemetry worker"]
  R --> RT["Right USB telemetry worker"]
  LP --> PCM["CM4 per-ear rings and PCM framing"]
  RP --> PCM
  LT --> T["CM4 telemetry framing"]
  RT --> T
  PCM --> A["Wired link to AGX receiver"]
  T --> A
  A --> P["Independent speech and spatial processing"]
  P --> Q["Qualified coherent experiments"]
```

Run inventory with one explicit allowlist entry per observed and approved USB
identity. Inventory reports physical USB port, transient bus/address, optional
serial and capture PCM endpoints. The operator identifies sides by plugging in
one labeled ear at a time. Persist side, port, asset ID, expected serial when
unique, VID/PID, firmware build/hash and verified channel mapping. Require
distinct L/R ports and a unique intended capture endpoint per side. Verify the
current USB address and endpoint immediately around open; reject a stale or
ambiguous snapshot. Re-enumerate on reconnect and open a new stream epoch.
Legacy `XVF3800.open()` remains suitable for its existing single-device script.
The bilateral design passes the selected PyUSB device into the existing
constructor, with a short timeout and bounded retries. Verify bus/address and
port chain before binding. Never detach ALSA's kernel driver.

| USB channels per ear | Provisional routing | Registration |
|---|---|---|
| 1–2 | P1/P2, configured processed | Verify firmware routing and near-mic stimulus |
| 3–6 | M1–M4, expected raw | Stimulate each physical quadrant and record channel permutation per ear |
| Separate control stream | Version, build/hash, DoA, VAD, beam energy and azimuth | Poll via allowlisted reads |
| Playback reference | OPEN | Later AEC trial |

The repository matrix lists circular 16 kHz six-channel USB firmware. Its
48 kHz circular entry is stereo. The upstream documentation describes a
broader naming scheme. Use the actual firmware and UAC/ALSA descriptor evidence
to qualify capabilities. Packing, valid-bit alignment and actual routing are OPEN.

Proposed interfaces for implementation and substitution in bench tests:

| Interface | Contract |
|---|---|
| PCM source `open(binding, expected_format)` / `read(max_frames, deadline)` / `close()` | Native ALSA `hw:` endpoint, exact negotiated rate/channels/packing, return original complete interleaved frames plus host receipt time. Fail closed on mismatch. |
| Telemetry source `poll(binding, timeout, attempts)` | Separate worker per ear using the existing read-only constructor. Log poll age and failures. A failed telemetry read leaves PCM running. |
| Acquisition worker `run(source, ring, stop)` | One PCM worker per ear. Advance host sample index by complete frames read. On unknown ALSA xrun/reset, open a new epoch. Keep rings and outbound queues bounded and count evictions. |
| Receiver `accept(record, session_registry)` | Validate registration, format, lengths and stream position before handing the ear's frames to perception. Declare gaps, stale records and duplicates. Reconnect resets epochs and re-registers metadata. |

## WD-05–08 · Timing, transport, perception and CM4 bench

Host monotonic receipt times and host-maintained sample indexes describe each
ear independently. Register known-position chirps with propagation correction,
then fit offset and relative sample rate and report residuals and uncertainty.
Compare clocks across hosts separately. Register the nearest valid head pose
with age and quality, and use per-ear coordinate transforms for vendor DoA.
Compare DoA with raw GCC-PHAT/TDOA and level cues. Preserve planar ambiguity
and confidence. Only enable coherent processing after G2, with calibrated
resampling written to a derived stream. Keep playback, AEC and actuation
outside the baseline.

[Binary frame proposal and synthetic example](transport-v1.md)

Provision 46.08 MB payload for 60 s of two six-channel 16 kHz streams with
32-bit containers, or 6.144 Mbit/s before transport overhead. The provisional
30-IMU load at 200 Hz and 48 B/observation adds 2.304 Mbit/s and 17.28 MB per
minute. Combined budget is 8.448 Mbit/s and 63.36 MB/minute before buffering
overhead, feedback and OS costs. During AGX outage retain only a bounded window
and surface the dropped range. Local status should display binding, rate,
clipping, levels, queue occupancy, gaps, telemetry age, clock uncertainty,
CPU/RSS, USB resets, temperature and receiver connection state. Recording is
opt-in.

### Bring-up and evidence checklist

1. **G0 / V01–V03.** On native CM4 Linux, record model, RAM, USB topology and
   Ethernet link. Use `lsusb -t`, `arecord -l` and
   `python scripts/inventory_cm4.py --usb-id VID:PID` with the verified hex IDs.
   Record port power and actual firmware. Inspect capture descriptors and
   verify native parameters and per-quadrant channel assignment. Capture into
   a controlled bench session only after format and mapping are verified.
2. **G1 / V02, V10.** Exercise two PCM workers, separate telemetry deadlines,
   bounded 60 s rings and the AGX receiver. Replug each ear, interrupt the
   network and inject queue pressure. Require explicit gaps and verify the
   other ear continues. Replay synthetic PCM before connecting hardware.
3. **G2 / V04–V07.** Sweep 120/135/150 mm with known-position chirps and record
   geometry revision, relative ppm and residuals. Provisional coherent gate is
   ≤0.25 sample RMS (15.625 µs at 16 kHz).
4. **G3 / V10.** Run one hour with synthetic 30-IMU traffic. Targets are
   <50% aggregate CPU, <1 GB incremental RAM, zero unreported audio gaps and
   <20 ms p95 from host read completion to send. Record buffer duration
   separately to characterize additional capture latency.
5. **G4 / V08–V09, V11–V13.** Log shell, fit, motion, noise, pose registration,
   independent fusion and reproducibility. Run coherent comparisons only after
   timing qualification. Record operator, assets, build, map, format, geometry,
   stimulus, noise, temperature, evidence path and gate disposition.

Actual PCB and inlet coordinates, core placement, firmware, PCM format, CM4
variant and port power, head envelope, link and clock performance remain OPEN.
