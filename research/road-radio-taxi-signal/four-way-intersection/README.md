# ROAD / RADIO / TAXI / TRAFFIC SIGNAL — source-preserving intake

Status: `USER-PROVIDED / UNVERIFIED / HOLD`
Mode: `SIMULATION ONLY`
Schema: `NO_VERSION`

## Verbatim source

> วิทยุ สี่แยก เรียกแท็กซี่ สีเขียว ไฟแดง

## Provisional decomposition

- `radio`: radio communication is mentioned; device, channel, speaker, and message are unknown.
- `intersection`: a four-way or other intersection is mentioned only as “สี่แยก”; exact geometry and location are unknown.
- `taxi_hail`: “เรียกแท็กซี่” indicates taxi hailing/calling, but caller, driver, service, and whether a taxi arrived are unknown.
- `signal_green`: green signal is mentioned; signal head, lane, direction, and phase timing are unknown.
- `signal_red`: red signal is mentioned; signal head, lane, direction, and phase timing are unknown.

The juxtaposition of green and red may describe different signal heads/directions or separate moments. Do not infer simultaneous conflicting indications, a malfunction, a traffic violation, or a crash.

## Evidence boundaries

- The current user message is the sole evidence for this note.
- No timestamp, event date, timezone, street, city, GPS, taxi registration, driver identity, radio frequency, or trip destination is provided.
- Do not identify a taxi driver or locate a person from this fragment.
- Do not contact a taxi service, dispatch a vehicle, send radio messages, or create a real-world trip.
- Do not treat this note as live traffic data or a report of an emergency.
- Preserve the original wording; append clarifications as new evidence.

## External research synthesis

1. FHWA's Traffic Signal Timing Manual explains that signal timing should support orderly movement, reduce certain crash risks, and provide appropriate pedestrian accessibility. Signal operation must be designed as a coordinated safety system, not interpreted from isolated colors alone:
   https://ops.fhwa.dot.gov/publications/fhwahop08024/chapter1.htm
2. FHWA's signalized-intersection guide describes pedestrian/vehicle conflict scenarios at intersections, including turning movements and red-light violations:
   https://www.fhwa.dot.gov/publications/research/safety/04091/02.cfm
3. Austroads' Guide to Traffic Management Part 10 describes traffic-control and communication devices and the role of signal aspects:
   https://austroads.gov.au/__data/assets/pdf_file/0026/342836/AGTM10-19-Guide-to-Traffic-Management-Part-10-Traffic-Control-and-Communication-Devices.pdf
4. FHWA's connected-device operations concept describes communications such as signal phase and timing and traveler-safety messages. This is an architecture reference only, not evidence that a radio/connected-vehicle system was present in this event:
   https://highways.fhwa.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-23-030.pdf

## Design rule for the simulation

Keep separate fields for:
- observed signal color,
- signal head / approach / movement,
- observation time,
- radio message and provenance,
- taxi-hail state (requested / acknowledged / assigned / arrived / unknown).

A green signal for one movement does not establish that a different movement is permitted. Never generate a movement instruction from color alone; require the correct signal head, approach, jurisdictional rules, and safe observation. For a real journey, follow the actual traffic signal and road signs, and do not use a phone/radio while driving.

## Scope

This is a research and memory record only. No live traffic control, taxi dispatch, navigation, external contact, or connected-app automation is authorized.
