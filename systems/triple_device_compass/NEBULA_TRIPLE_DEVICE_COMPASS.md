# NEBULA N-001 — Triple Device Compass Network

- Version: NO_VERSION
- Mode: SIMULATION_ONLY
- Integration: NOT_AUTHORIZED
- Live sync: NOT_ENABLED

## System topology

**Core pair:** BLACK_BOX + RING_WATCH.

1. **BLACK_BOX** — electric-cell power source, processing hub, master-clock authority.
2. **RING_WATCH** — signal receiver linked to the black box. Specific sensing and radio capabilities remain unspecified.
3. **STEREO_COMPASS_HEADSET** — compass sensor input and synchronized left/right audio output.

## Flows

- Data: RING → BLACK_BOX → HEADSET
- Direction: COMPASS → BLACK_BOX → STEREO

The compass sensor is assigned to the headset by this specification. Do not assume a particular radio protocol, codec, sensor accuracy, battery chemistry, or device capability until hardware specifications are supplied.

## Synchronization contract

Every packet carries a monotonic timestamp and source identifier. The black box is the logical master clock. Validate clock offset, packet age, dropped packets, end-to-end latency, and left/right channel skew before enabling real-time behavior.

## Required validation gates

- Compass calibration and heading reference check.
- Magnetic-interference survey, including nearby speakers, magnets, motors, and enclosure materials.
- Left/right channel synchronization and channel identity test.
- Signal-latency and packet-loss measurement.
- Battery voltage/current/temperature monitoring according to cell specifications.
- Disconnect detection, stale-packet rejection, and safe fallback behavior.

## Simulation boundaries

The Python scaffold models packet routing and an illustrative audio-direction command only. It does not connect to hardware, transmit radio signals, play audio, measure a real compass, or provide validated navigation. The quadrant mapping is a placeholder and must not be used for real-world navigation.

## Integration policy

ADD_MORE_NEVER_ERASE=ACTIVE  
VERIFY_BEFORE_INTEGRATION=ACTIVE  
LIVE_SYNC=NOT_ENABLED  
NO_AUTOMATIC_MERGE=ACTIVE  
UNKNOWN_SOURCE=HOLD

Real integration requires confirmed device datasheets, interfaces, radio protocol, power budget, clock strategy, compass calibration procedure, acoustic design, and bench-test evidence.
