"""
NEBULA N-001 — Triple Device Compass Network
Simulation scaffold only. No hardware, Bluetooth, medical sensing, or live sync.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from math import isfinite
from typing import Optional
import json
import time

PROJECT = "NEBULA_N-001"
SYSTEM = "TRIPLE_DEVICE_COMPASS_NETWORK"
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"

class LinkState(str, Enum):
    DISCONNECTED = "DISCONNECTED"
    CONNECTED = "CONNECTED"
    UNKNOWN = "UNKNOWN"

@dataclass
class SignalPacket:
    source: str
    timestamp_ms: int
    kind: str
    value: dict
    quality: Optional[float] = None

@dataclass
class Validation:
    compass_calibrated: bool = False
    magnetic_interference_checked: bool = False
    left_right_channel_sync: bool = False
    signal_latency_checked: bool = False
    battery_monitoring: bool = False
    link_state: LinkState = LinkState.UNKNOWN

class MasterClock:
    @staticmethod
    def now_ms() -> int:
        return time.monotonic_ns() // 1_000_000

    @staticmethod
    def utc_iso() -> str:
        return datetime.now(timezone.utc).isoformat()

class BlackBox:
    def __init__(self) -> None:
        self.power_source = "ELECTRIC_CELLS"
        self.role = "PROCESSING_HUB"
        self.clock = MasterClock()
        self.validation = Validation()
        self.last_ring_packet: Optional[SignalPacket] = None
        self.last_compass_packet: Optional[SignalPacket] = None
        self.event_log: list[dict] = []

    def receive(self, packet: SignalPacket) -> dict:
        if packet.timestamp_ms < 0:
            raise ValueError("timestamp_ms must be non-negative")
        if packet.source == "RING_WATCH":
            self.last_ring_packet = packet
        elif packet.source == "STEREO_COMPASS_HEADSET":
            self.last_compass_packet = packet
        else:
            raise ValueError("unrecognized packet source")
        event = {"received_at_ms": self.clock.now_ms(),
                 "packet": asdict(packet), "route": "BLACK_BOX"}
        self.event_log.append(event)
        return event

    def route_to_headset(self, payload: dict) -> SignalPacket:
        return SignalPacket("BLACK_BOX", self.clock.now_ms(),
                            "DIRECTIONAL_AUDIO_COMMAND", payload)

class RingWatch:
    def make_packet(self, signal_name: str, signal_value: dict) -> SignalPacket:
        return SignalPacket("RING_WATCH", MasterClock.now_ms(),
                            signal_name, signal_value)

class StereoCompassHeadset:
    def make_compass_packet(self, heading_degrees: float) -> SignalPacket:
        if not isfinite(heading_degrees) or not 0 <= heading_degrees < 360:
            raise ValueError("heading must be finite and in [0, 360)")
        return SignalPacket("STEREO_COMPASS_HEADSET", MasterClock.now_ms(),
                            "COMPASS_HEADING",
                            {"heading_degrees": heading_degrees})

    def map_heading_to_audio(self, heading_degrees: float) -> dict:
        if not isfinite(heading_degrees) or not 0 <= heading_degrees < 360:
            raise ValueError("heading must be finite and in [0, 360)")
        # Illustrative placeholder only; not calibrated navigation.
        if heading_degrees < 90 or heading_degrees >= 270:
            return {"left": "orientation cue", "right": "orientation cue",
                    "mode": "CENTERED_REFERENCE"}
        return {"left": "low-level cue", "right": "direction cue",
                "mode": "ILLUSTRATIVE_RIGHT_BIAS"}

class NebulaTripleDeviceSystem:
    def __init__(self) -> None:
        self.black_box = BlackBox()
        self.ring = RingWatch()
        self.headset = StereoCompassHeadset()

    def simulate_cycle(self, ring_signal: dict, heading_degrees: float) -> dict:
        ring_event = self.black_box.receive(
            self.ring.make_packet("RING_SIGNAL", ring_signal))
        compass_event = self.black_box.receive(
            self.headset.make_compass_packet(heading_degrees))
        audio_command = self.black_box.route_to_headset(
            self.headset.map_heading_to_audio(heading_degrees))
        return {"project": PROJECT, "system": SYSTEM, "version": VERSION,
                "mode": MODE, "data_flow": "RING>BLACK_BOX>HEADSET",
                "direction_flow": "COMPASS>BLACK_BOX>STEREO",
                "ring_event": ring_event, "compass_event": compass_event,
                "audio_command": asdict(audio_command),
                "validation": asdict(self.black_box.validation),
                "live_sync": False, "hardware_connected": False}

if __name__ == "__main__":
    system = NebulaTripleDeviceSystem()
    print(json.dumps(system.simulate_cycle(
        {"example": "SIMULATED_SIGNAL"}, 45.0), indent=2, default=str))
