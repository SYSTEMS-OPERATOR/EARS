# EARS PCM framing v1 proposal

Initial candidate is a framed reliable stream over authenticated TLS on the
restricted wired link. Use separate PCM connections per ear and a separate
telemetry/control connection. Bound sender queues and send deadlines. On
deadline failure, close the connection and start a new epoch on reconnect.
Transport selection, authentication provisioning and latency are OPEN.

A session registry, sent reliably before PCM, establishes session UUID, source
and asset identities, USB port and optional serial, firmware build/hash,
channel map and routing verification, sample rate, container/valid bits,
endianness, calibration ID and geometry revision. Optional time estimates and
head pose records carry the source/epoch and applicable sample index or range,
quality and age. Unknown hardware timing is represented explicitly.

All header fields are network byte order. PCM payload retains the registered
native byte order and channel interleave. The fixed header is 72 bytes.

| Offset | Type | Meaning |
|---:|---|---|
| 0 | 4 bytes | ASCII EARS |
| 4 | u8 | Version 1 |
| 5 | u8 | Source, 1=L, 2=R |
| 6 | u16 | Flags, bit 0 discontinuity, bit 1 synthetic |
| 8 | 16 bytes | Session UUID |
| 24 | u32 | Stream epoch |
| 28 | u32 | Payload byte count, capped at 65536 |
| 32 | u64 | Sequence within epoch |
| 40 | u64 | First host sample index within epoch |
| 48 | u64 | CM4 monotonic read-completion ns |
| 56 | u64 | Capture-clock uncertainty ns, all ones means unknown |
| 64 | u32 | Frame count |
| 68 | u32 | Reserved, zero |

Require positive frame count and payload size equal to frame count times
registered bytes per interleaved frame. A missing sequence or sample range
raises a gap event with no interpolation. An epoch change implies disruption
even if the old stream ended without an explicit flag. Reject malformed
headers, unknown sessions, unsupported flags and overlapping playback ranges.
Use the transport's authenticated integrity plus these structural checks.
If testing UDP later, define an explicit fragment envelope and bounded expiry
with chunks sized to measured path MTU. A 10 ms six-channel 32-bit PCM record
has 3840 payload bytes and needs chunking on typical Ethernet UDP.

Synthetic example, one frame with six S32_LE values (1, 2, 3, 4, 5, 6).
These bytes describe a test session with all-zero UUID, left source, epoch 1,
sequence/sample index 0, read-completion 1,000,000 ns and unknown uncertainty.

```text
45415253 01010003
00000000 00000000 00000000 00000000
00000001 00000018
00000000 00000000
00000000 00000000
00000000 000f4240
ffffffff ffffffff
00000001 00000000
01000000 02000000 03000000 04000000 05000000 06000000
```
