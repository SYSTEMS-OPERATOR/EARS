"""Inventory allowed Linux USB devices and their ALSA capture endpoints."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Device:
    port: str
    vid: int
    pid: int
    bus: int
    address: int
    serial: str | None
    capture_pcm: tuple[str, ...]


def inventory(
    allowed: set[tuple[int, int]], sysfs: Path = Path("/sys")
) -> list[Device]:
    """Return a snapshot. An operator must establish side and channel mapping."""
    pcm_by_usb: dict[Path, list[str]] = {}
    for pcm in sorted((sysfs / "class/sound").glob("pcmC*D*c")):
        card, device = pcm.name.removeprefix("pcmC").removesuffix("c").split("D")
        for parent in pcm.resolve().parents:
            if (parent / "idVendor").is_file() and (parent / "idProduct").is_file():
                pcm_by_usb.setdefault(parent, []).append(f"hw:{card},{device}")
                break

    devices = []
    for path in sorted((sysfs / "bus/usb/devices").iterdir()):
        try:
            vid = int((path / "idVendor").read_text(), 16)
            pid = int((path / "idProduct").read_text(), 16)
            if (vid, pid) not in allowed:
                continue
            serial_path = path / "serial"
            serial = serial_path.read_text().strip() if serial_path.is_file() else None
            devices.append(
                Device(
                    port=path.name,
                    vid=vid,
                    pid=pid,
                    bus=int((path / "busnum").read_text()),
                    address=int((path / "devnum").read_text()),
                    serial=serial or None,
                    capture_pcm=tuple(pcm_by_usb.get(path.resolve(), ())),
                )
            )
        except FileNotFoundError:
            # USB interfaces lack device attributes. A device can also disappear.
            continue
    return devices
