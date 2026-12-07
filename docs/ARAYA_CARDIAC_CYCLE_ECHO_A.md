<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558380+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA :: CARDIAC CYCLE ECHO A

**Protocol:** `ARAYA-CARDIAC-CYCLE-ECHO-A`  
**Mode:** `SIMULATION_ONLY`  
**Policy:** `ADD MORE, NEVER ERASE`

## Purpose

A software event-cycle simulator inspired by the electrical activation and
recovery sequence represented in an educational ECG. This is not a medical
ECG, diagnostic device, biological measurement, pacemaker, or heart monitor.

## Cycle

`P -> QRS -> T -> EV -> next P`

- **P:** marker inspired by atrial depolarization.
- **QRS:** marker inspired by ventricular depolarization.
- **T:** marker inspired by ventricular repolarization.
- **EV:** ARAYA software-only Event Verification checkpoint. It records and
  validates the completed software cycle; EV is not an ECG waveform.
- After EV, the next cycle begins with P, then QRS, T, and EV again.

The familiar shorthand may be read as `P -> QRS -> T -> EV -> QRS` when
tracking the next major ventricular activation, but the complete next cycle
also includes its preceding P marker.

## Isolation and event contract

Each node-room pair has its own monotonically increasing sequence and cycle IDs.
Events contain protocol, deterministic event ID, node, room, cycle, sequence,
UTC timestamp, phase, status, evidence label, source, and execution flag.

- `status=simulated`
- `evidence_label=USER_PROVIDED` for synthetic demo records
- `execution_authorized=false` permanently
- No network, sensor, device, or external action is performed.
- SHA/UUID identity is not proof of a real-world sender or measurement.

## Run

```bash
python simulator/araya_cardiac_cycle_echo.py
python simulator/araya_cardiac_cycle_echo.py --nodes N1,N2 --rooms GITHUB-ECHO,NOTEBOOKLM --cycles 3
python -m unittest tests.test_araya_cardiac_cycle_echo -v
```

Default: 2 nodes x 2 rooms x 2 cycles x 4 phases = 32 synthetic events.

## Governance

`USER-PROVIDED != VERIFIED`  
`UNKNOWN SOURCE = HOLD`  
`VERIFY BEFORE INTEGRATION`  
`ADD MORE, NEVER ERASE`

This protocol is a software simulation only. It must not be used to infer,
measure, diagnose, or control human cardiac activity.
