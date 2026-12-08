"""Append-only HOLD propagation for N001 research rooms; simulation metadata only."""
from __future__ import annotations
ROOMS = ("01","02","03","04","05","06")
REQUIRED = ("event_id","origin_room","reason_code","source_id")

def propagate_hold(event, room_codes=ROOMS):
    """Create one immutable HOLD receipt per room. Missing provenance never clears HOLD."""
    missing=[k for k in REQUIRED if not event.get(k)]
    if event.get("status") != "HOLD":
        raise ValueError("Only explicit HOLD events may be propagated")
    if event.get("promotion_allowed") is True:
        raise ValueError("A HOLD event cannot authorize promotion")
    if missing:
        reason="HOLD_INCOMPLETE_PROVENANCE"
    else:
        reason=event["reason_code"]
    if not isinstance(room_codes,(list,tuple)) or not room_codes:
        raise ValueError("At least one destination room is required")
    receipts=[]
    for room in room_codes:
        receipts.append({
            "event_id":event.get("event_id"),
            "parent_event_id":event.get("parent_event_id"),
            "room_code":str(room),
            "state":"HOLD",
            "reason_code":reason,
            "source_id":event.get("source_id"),
            "origin_room":event.get("origin_room"),
            "lineage":list(event.get("lineage",[]))+[event.get("event_id")],
            "quarantined":True,
            "promotion_allowed":False,
            "release_requires":["SOURCE_VERIFIED","PERMISSION_GRANTED","EVIDENCE_REVIEWED","INTEGRITY_PASSED","HUMAN_REVIEWER_ID"]
        })
    return {"status":"HOLD","hold_receipts":receipts,"room_count":len(receipts),
            "promotion_allowed":False,"source_event_preserved":True}

def release_to_review(event, approvals):
    """A fully reviewed HOLD may move only to REVIEW_READY, never directly to ACCEPTED."""
    required=("source_verified","permission_granted","evidence_reviewed","integrity_passed","reviewer_id")
    missing=[k for k in required if not approvals.get(k)]
    if missing:
        return {"status":"HOLD","released":False,"missing_approvals":missing,
                "promotion_allowed":False}
    return {"status":"REVIEW_READY","released":True,"promotion_allowed":False,
            "prior_hold_event_id":event.get("event_id"),
            "reviewer_id":approvals["reviewer_id"],
            "next_gate":"INDEPENDENT_REVIEW_REQUIRED"}
