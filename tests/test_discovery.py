from pathlib import Path

from ears.discovery import inventory


def test_identical_usb_devices_follow_ports_after_replug(tmp_path: Path):
    usb = tmp_path / "bus/usb/devices"
    sound = tmp_path / "class/sound"
    usb.mkdir(parents=True)
    sound.mkdir(parents=True)

    def connect(port: str, address: int, card: int) -> Path:
        target = tmp_path / "devices" / port
        pcm = target / f"{port}:1.0/sound/card{card}/pcmC{card}D0c"
        pcm.mkdir(parents=True)
        for key, value in {
            "idVendor": "2886",
            "idProduct": "001a",
            "busnum": "1",
            "devnum": str(address),
            "serial": "identical",
        }.items():
            (target / key).write_text(value)
        (usb / port).symlink_to(target)
        (sound / pcm.name).symlink_to(pcm)
        # Playback is irrelevant to capture inventory.
        (sound / f"pcmC{card}D0p").symlink_to(pcm)
        return pcm

    connect("1-1", 3, 0)
    right = connect("1-2", 4, 1)
    allowed = {(0x2886, 0x001A)}
    assert [(d.port, d.capture_pcm) for d in inventory(allowed, tmp_path)] == [
        ("1-1", ("hw:0,0",)),
        ("1-2", ("hw:1,0",)),
    ]
    (usb / "1-2").unlink()
    (sound / right.name).unlink()
    assert [d.port for d in inventory(allowed, tmp_path)] == ["1-1"]
    connect("1-2", 7, 2)
    rebound = inventory(allowed, tmp_path)[1]
    assert (rebound.port, rebound.address, rebound.capture_pcm) == (
        "1-2",
        7,
        ("hw:2,0",),
    )
    assert inventory({(0xFFFF, 0xFFFF)}, tmp_path) == []
