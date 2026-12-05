import React, { useEffect, useMemo, useRef, useState } from "react";

const MODELS = ["gemini-4-hydrogen", "gemini-3.8-flash"];
const PHASES = ["P", "Q", "R", "S", "T"];
const ARCHIVE_KEY = "nebula-n001-araya-continuity-v1";

function loadArchive() {
  try { const value = JSON.parse(localStorage.getItem(ARCHIVE_KEY) || "[]"); return Array.isArray(value) ? value : []; }
  catch { return []; }
}
function makeId(prefix) { return prefix + "-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 8); }
function downloadJson(name, value) {
  const blob = new Blob([JSON.stringify(value, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a"); a.href = url; a.download = name; a.click();
  URL.revokeObjectURL(url);
}

function EchoCanvas({ coords, phase }) {
  const ref = useRef(null);
  useEffect(() => {
    const canvas = ref.current; if (!canvas) return;
    const ratio = window.devicePixelRatio || 1;
    const width = Math.max(280, canvas.clientWidth);
    const height = 220;
    canvas.width = width * ratio; canvas.height = height * ratio;
    const ctx = canvas.getContext("2d"); ctx.scale(ratio, ratio);
    ctx.clearRect(0, 0, width, height);
    ctx.strokeStyle = "#302c45"; ctx.lineWidth = 1;
    for (let i = 1; i < 5; i++) { ctx.beginPath(); ctx.moveTo(width*i/5, 0); ctx.lineTo(width*i/5, height); ctx.stroke(); }
    for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.moveTo(0, height*i/4); ctx.lineTo(width, height*i/4); ctx.stroke(); }
    const x = Math.max(0, Math.min(1, Number(coords.x)/100)) * width;
    const y = height - Math.max(0, Math.min(1, Number(coords.y)/100)) * height;
    const z = Math.max(0, Math.min(100, Number(coords.z))) / 100;
    ctx.strokeStyle = "#8ce6df"; ctx.lineWidth = 2; ctx.beginPath();
    ctx.moveTo(0, height*.72); ctx.lineTo(width*.15, height*.72);
    ctx.lineTo(width*.2, height*.64); ctx.lineTo(width*.25, height*.72);
    ctx.lineTo(width*.34, height*.72); ctx.lineTo(width*.38, height*.9);
    ctx.lineTo(width*.42, height*.15); ctx.lineTo(width*.46, height*.94);
    ctx.lineTo(width*.5, height*.72); ctx.lineTo(width*.66, height*.72);
    ctx.lineTo(width*.74, height*.45); ctx.lineTo(width*.82, height*.72);
    ctx.lineTo(width, height*.72); ctx.stroke();
    ctx.beginPath(); ctx.arc(x, y, 7 + z*8, 0, Math.PI*2); ctx.fillStyle = "#ff91c9"; ctx.fill();
    ctx.fillStyle = "#bdb5d0"; ctx.font = "11px system-ui";
    ctx.fillText("X " + coords.x + " / Y " + coords.y + " / Z " + coords.z + " / T " + coords.t, 12, 17);
    ctx.fillText("PHASE " + phase + " · SYNTHETIC ECHO", 12, height-10);
  }, [coords, phase]);
  return <canvas className="echo-canvas" ref={ref} aria-label="X Y Z T simulation canvas" />;
}

function App() {
  const [tab, setTab] = useState(0);
  const [phaseIndex, setPhaseIndex] = useState(0);
  const [coords, setCoords] = useState({ x: 42, y: 58, z: 20, t: 1 });
  const [evidence, setEvidence] = useState("USER_PROVIDED");
  const [sideEffectRequested, setSideEffectRequested] = useState(false);
  const [sideEffectApproved, setSideEffectApproved] = useState(false);
  const [model, setModel] = useState(MODELS[1]);
  const [prompt, setPrompt] = useState("Review this fictional Echo Room event. Identify unknown evidence and keep all external actions disabled.");
  const [apiBusy, setApiBusy] = useState(false);
  const [apiResult, setApiResult] = useState(null);
  const [apiError, setApiError] = useState("");
  const [gpChecks, setGpChecks] = useState([false, false, false, false, false, false]);
  const [gpName, setGpName] = useState("");
  const [gpSigned, setGpSigned] = useState(false);
  const [experiment, setExperiment] = useState({ title: "ARAYA Echo cycle", hypothesis: "", inputs: "", expected: "", observed: "", conclusion: "" });
  const [archive, setArchive] = useState(loadArchive);
  const [deviceType, setDeviceType] = useState("browser");
  const [deviceId, setDeviceId] = useState("ARAYA-NODE-001");
  const [roomId, setRoomId] = useState("NEBULA-ECHO-ROOM");

  const safetyState = evidence === "UNKNOWN" || (sideEffectRequested && !sideEffectApproved) ? "HOLD" : "SIMULATION_READY";
  const gpPass = gpChecks.every(Boolean) && gpSigned && gpName.trim().length > 1;
  const deviceSchema = useMemo(() => ({
    protocol: "ARAYA-ECHO-ROOM-A",
    node_id: deviceId,
    room_id: roomId,
    device_type: deviceType,
    mode: "SIMULATION_ONLY",
    simulation_only: true,
    hardware_connected: false,
    execution_authorized: false,
    evidence_status: "USER_PROVIDED",
    permissions: { read: false, write: false, command: false },
    transport: "NOT_CONNECTED"
  }), [deviceType, deviceId, roomId]);

  useEffect(() => { localStorage.setItem(ARCHIVE_KEY, JSON.stringify(archive)); }, [archive]);

  function appendArchive(kind, payload) {
    const entry = { record_id: makeId("N001"), kind, created_at_utc: new Date().toISOString(), mode: "SIMULATION_ONLY", payload };
    setArchive(previous => [...previous, entry]);
  }
  function runPhase() {
    setPhaseIndex(index => {
      const next = (index + 1) % PHASES.length;
      setCoords(c => ({ ...c, t: c.t + 1 }));
      return next;
    });
  }
  async function runSection11() {
    setApiBusy(true); setApiError(""); setApiResult(null);
    try {
      const response = await fetch("/api/lab/section11-check", {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ model, input: prompt })
      });
      const body = await response.json();
      if (!response.ok) throw new Error(body.message || body.error || "REQUEST_FAILED");
      setApiResult(body.result);
      appendArchive("SECTION11_INTERACTION", { model: body.model, store: false, result: body.result });
    } catch (error) { setApiError(error.message || "REQUEST_FAILED"); }
    finally { setApiBusy(false); }
  }
  function signGpReview() {
    if (gpChecks.every(Boolean) && gpName.trim().length > 1) setGpSigned(true);
  }
  function updateGp(index, value) {
    setGpChecks(old => old.map((item, i) => i === index ? value : item));
    setGpSigned(false);
  }
  function saveExperiment() {
    appendArchive("SECTION12_EXPERIMENT_RECORD", { ...experiment, safety_gate: safetyState });
  }
  function saveBridgeSchema() {
    appendArchive("DEVICE_BRIDGE_SCHEMA_DRAFT", deviceSchema);
  }

  return <div className="app-shell">
    <header className="topbar">
      <div><div className="eyebrow">NEBULA N-001</div><h1>ARAYA MODEL LAB</h1><p>Echo · Interactions · Continuity · Device Schema</p></div>
      <div className="seal">N-001<br/><b>SIM</b></div>
    </header>
    <div className="persistent-banner" role="status">MODE: SIMULATION_ONLY <span>|</span> GITHUB: NOT_CONNECTED <span>|</span> NOTEBOOKLM: NOT_CONNECTED <span>|</span> HARDWARE: NOT_CONNECTED</div>
    <nav className="tabs" aria-label="Lab sections">
      {["01 · ECHO ROOM", "02 · INTERACTIONS + ARCHIVE", "03 · DEVICE BRIDGE"].map((label, i) => <button key={label} className={tab === i ? "tab active" : "tab"} onClick={() => setTab(i)}>{label}</button>)}
    </nav>

    {tab === 0 && <main className="content">
      <div className="section-heading"><div><div className="eyebrow">SECTION 01</div><h2>Echo Room &amp; Time Cell Simulator</h2></div><span className={"gate " + (safetyState === "HOLD" ? "hold" : "ready")}>{safetyState}</span></div>
      <div className="panel">
        <div className="panel-title"><h3>X / Y / Z / T Coordinate Field</h3><span className="tag">LOCAL SYNTHETIC DATA</span></div>
        <EchoCanvas coords={coords} phase={PHASES[phaseIndex]} />
        <div className="coordinate-grid">
          {["x","y","z","t"].map(axis => <label key={axis}>{axis.toUpperCase()}<input type="number" value={coords[axis]} onChange={e => setCoords(c => ({ ...c, [axis]: Number(e.target.value) }))} /></label>)}
        </div>
        <div className="phase-row">{PHASES.map((p, i) => <span key={p} className={i === phaseIndex ? "phase current" : "phase"}>{p}</span>)}</div>
        <button className="primary" onClick={runPhase}>Advance one Echo phase</button>
        <button className="quiet" onClick={() => { setPhaseIndex(0); setCoords(c => ({...c, t: 0})); }}>Reset simulation</button>
      </div>
      <div className="panel">
        <div className="panel-title"><h3>Safety Gate</h3><span className="tag">NO SIDE EFFECTS EXECUTED</span></div>
        <label>Evidence label<select value={evidence} onChange={e => setEvidence(e.target.value)}><option>USER_PROVIDED</option><option>VERIFIED</option><option>DISPUTED</option><option>UNKNOWN</option></select></label>
        <label className="checkline"><input type="checkbox" checked={sideEffectRequested} onChange={e => {setSideEffectRequested(e.target.checked); setSideEffectApproved(false);}} /> Proposed external side effect (simulation marker only)</label>
        {sideEffectRequested && <label className="checkline"><input type="checkbox" checked={sideEffectApproved} onChange={e => setSideEffectApproved(e.target.checked)} /> Human approval recorded for this simulated proposal</label>}
        <p className="helper">{safetyState === "HOLD" ? "HOLD: UNKNOWN evidence or an unapproved side-effect proposal blocks readiness." : "SIMULATION_READY: labels are explicit and no unapproved side effect is pending."} This gate never executes an external action.</p>
        <button className="secondary" onClick={() => appendArchive("ECHO_TIME_CELL_EVENT", { phase: PHASES[phaseIndex], coordinates: coords, evidence, safety_gate: safetyState, side_effects_executed: false })}>Append Echo event to archive</button>
      </div>
    </main>}

    {tab === 1 && <main className="content">
      <div className="section-heading"><div><div className="eyebrow">SECTION 11</div><h2>Interactions API Tester</h2></div><span className="tag">SERVER-SIDE KEY ONLY</span></div>
      <div className="panel">
        <p className="helper">Gemini API requests run through the Node server and may consume Google API quota. The browser never receives GEMINI_API_KEY. Requests use store: false and the Section 6 governance instruction; no other external action is enabled.</p>
        <label>Model<select value={model} onChange={e => setModel(e.target.value)}>{MODELS.map(m => <option key={m}>{m}</option>)}</select></label>
        <label>Prompt<textarea maxLength={8000} value={prompt} onChange={e => setPrompt(e.target.value)} rows={5}/></label>
        <div className="button-row"><button className="primary" disabled={apiBusy || !prompt.trim()} onClick={runSection11}>{apiBusy ? "Checking…" : "Run Section 11 check"}</button><span className="helper">Max 8,000 characters · 10 requests/minute/IP</span></div>
        {apiError && <pre className="error">{apiError}</pre>}
        {apiResult && <><h4>Structured result</h4><pre className="json">{JSON.stringify(apiResult, null, 2)}</pre></>}
      </div>
      <div className="section-heading"><div><div className="eyebrow">GP REVIEW</div><h2>Human GP Sign-off</h2></div><span className={"gate " + (gpPass ? "ready" : "hold")}>{gpPass ? "PASS" : "HOLD"}</span></div>
      <div className="panel">
        <p className="helper">PASS requires all six checks plus an explicit human GP sign-off. Any changed check invalidates the previous sign-off.</p>
        {["Source and provenance are identified","Permission boundary is explicit","Evidence labels distinguish verified and unknown","No external exchange or side effect is executed","Schema and event integrity are reviewed","Unknown items remain on HOLD; no overwrite"].map((item, i) => <label className="checkline" key={item}><input type="checkbox" checked={gpChecks[i]} onChange={e => updateGp(i, e.target.checked)}/>{item}</label>)}
        <label>Human GP reviewer name<input value={gpName} onChange={e => {setGpName(e.target.value);setGpSigned(false);}} placeholder="Enter reviewer name"/></label>
        <button className="primary" disabled={!gpChecks.every(Boolean) || gpName.trim().length < 2} onClick={signGpReview}>Confirm Human GP Sign-off</button>
        {gpPass && <p className="success">PASS · Signed by {gpName.trim()} · {new Date().toISOString()}</p>}
        <button className="secondary" onClick={() => appendArchive("GP_REVIEW", { result: gpPass ? "PASS" : "HOLD", checks: gpChecks, reviewer: gpPass ? gpName.trim() : null, human_sign_off: gpPass })}>Append GP review record</button>
      </div>
      <div className="section-heading"><div><div className="eyebrow">SECTION 12</div><h2>Experiment Record Generator</h2></div><span className="tag">APPEND-ONLY</span></div>
      <div className="panel">
        {Object.entries({title:"Experiment title",hypothesis:"Hypothesis",inputs:"Inputs / source",expected:"Expected result",observed:"Observed result",conclusion:"Conclusion / uncertainty"}).map(([key,label]) => <label key={key}>{label}{key === "title" ? <input value={experiment[key]} onChange={e => setExperiment(v => ({...v,[key]:e.target.value}))}/> : <textarea rows={2} value={experiment[key]} onChange={e => setExperiment(v => ({...v,[key]:e.target.value}))}/>}</label>)}
        <button className="primary" disabled={!experiment.title.trim()} onClick={saveExperiment}>Generate &amp; append experiment record</button>
      </div>
      <div className="section-heading"><div><div className="eyebrow">MINTRA</div><h2>Continuity Archive</h2></div><span className="tag">ADD MORE, NEVER ERASE</span></div>
      <div className="panel">
        <div className="archive-head"><p className="helper">{archive.length} append-only records · stored in this browser only</p><button className="secondary" onClick={() => downloadJson("NEBULA-N001-CONTINUITY-ARCHIVE.json", { policy:"ADD MORE, NEVER ERASE", mode:"SIMULATION_ONLY", records:archive })}>Export JSON</button></div>
        <div className="archive-list">{archive.slice().reverse().slice(0,12).map(entry => <div className="archive-item" key={entry.record_id}><b>{entry.kind}</b><span>{entry.created_at_utc}</span><code>{entry.record_id}</code></div>)}</div>
        <p className="helper">No delete or overwrite control is provided. Clearing browser storage or browser data can still remove this local copy; export backups regularly.</p>
      </div>
    </main>}

    {tab === 2 && <main className="content">
      <div className="section-heading"><div><div className="eyebrow">BRIDGE SCHEMA</div><h2>Device Bridge Builder</h2></div><span className="gate hold">HARDWARE LOCKED</span></div>
      <div className="panel">
        <p className="helper">Create a portable schema draft for an ESP32, phone, or browser node. Connection and execution flags are immutable safety constants in this prototype.</p>
        <label>Device class<select value={deviceType} onChange={e => setDeviceType(e.target.value)}><option value="esp32">ESP32</option><option value="phone">Phone</option><option value="browser">Browser</option></select></label>
        <label>Node ID<input value={deviceId} onChange={e => setDeviceId(e.target.value)} maxLength={80}/></label>
        <label>Room ID<input value={roomId} onChange={e => setRoomId(e.target.value)} maxLength={80}/></label>
        <pre className="json">{JSON.stringify(deviceSchema, null, 2)}</pre>
        <div className="lock-grid"><div><span>hardware_connected</span><b>false · LOCKED</b></div><div><span>simulation_only</span><b>true · LOCKED</b></div><div><span>execution_authorized</span><b>false · LOCKED</b></div></div>
        <button className="primary" onClick={() => downloadJson("ARAYA-DEVICE-BRIDGE-SCHEMA.json", deviceSchema)}>Export schema JSON</button>
        <button className="secondary" onClick={saveBridgeSchema}>Append schema to continuity archive</button>
      </div>
    </main>}

    <footer>LAW = LOVE = ANCHOR · VERIFY BEFORE INTEGRATION · UNKNOWN SOURCE = HOLD · SIMULATION ONLY</footer>
  </div>;
}

export default App;
