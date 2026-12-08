"""N001 catering record validator. Not a food-safety or legal certification tool."""
ALLOWED_EVENT_TYPES = {
    "WEDDING_RECEPTION", "ENGAGEMENT_CEREMONY", "BANQUET",
    "CORPORATE_EVENT", "PRIVATE_PARTY", "COMMUNITY_EVENT",
}
ALLOWED_SERVICE_MODELS = {
    "BUFFET", "PLATED", "COCKTAIL", "FOOD_STATIONS",
    "BOXED_MEALS", "THAI_CEREMONY",
}
HOLD_FLAGS = {
    "unverified_allergen_or_cross_contact", "unknown_food_source",
    "missing_lot_traceability", "temperature_excursion",
    "contamination_suspected", "unsafe_water_or_handwash",
    "food_handler_hygiene_issue", "unsafe_venue_or_blocked_fire_egress",
    "power_or_cold_chain_failure", "severe_weather_without_contingency",
    "guest_count_exceeds_capacity",
}


def validate_event(event):
    if not isinstance(event, dict):
        return {"state": "HOLD_INVALID_EVENT", "errors": ["EVENT_NOT_OBJECT"]}
    errors = []
    if not isinstance(event.get("event_id"), str) or not event["event_id"].strip():
        errors.append("EVENT_ID_REQUIRED")
    if event.get("event_type") not in ALLOWED_EVENT_TYPES:
        errors.append("UNKNOWN_EVENT_TYPE")
    if event.get("service_model") not in ALLOWED_SERVICE_MODELS:
        errors.append("UNKNOWN_SERVICE_MODEL")
    if event.get("estimated_guest_count", 0) < 0 or event.get("guaranteed_guest_count", 0) < 0:
        errors.append("GUEST_COUNT_CANNOT_BE_NEGATIVE")
    if event.get("synthetic") is True and event.get("evidence_label") != "SYNTHETIC_ONLY_NOT_REAL_EVENT_DATA":
        errors.append("SYNTHETIC_DATA_MUST_BE_LABELLED")
    flags = set(event.get("safety_hold_conditions", []))
    if flags & HOLD_FLAGS and event.get("food_safety_released") is True:
        errors.append("FOOD_SAFETY_RELEASE_BLOCKED")
    if event.get("stage") in {"APPROVED", "PRODUCTION_READY", "SERVICE_READY", "CLOSED"}:
        required = ("event_date", "venue_address", "menu_revision",
                    "guaranteed_guest_count", "client_approval_reference")
        missing = [key for key in required if event.get(key) in (None, "", 0)]
        if missing:
            errors.append("EVENT_EVIDENCE_MISSING:" + ",".join(missing))
    if event.get("stage") == "CLOSED" and not event.get("client_acceptance_reference"):
        errors.append("CLIENT_ACCEPTANCE_REQUIRED")
    if errors:
        return {"state": "HOLD_DATA_OR_SAFETY", "errors": errors}
    return {
        "state": "RECORD_VALIDATION_ONLY",
        "event_id": event["event_id"],
        "live_booking": False,
        "food_safety_certified": False,
        "legal_compliance_certified": False,
    }
