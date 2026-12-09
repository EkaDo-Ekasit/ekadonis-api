"""Read-only NEBULA cross-system capability registry.
Importing this module performs no network access, writes, scheduling or actions.
"""
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
STATUS = "ARCHITECTURE_ONLY"
PIPELINE = (
    "DISCOVER", "AUTHORIZE", "FETCH_MINIMUM", "NORMALIZE", "DEDUPLICATE",
    "SOURCE_VERIFY", "ANALYZE", "CROSS_LINK", "HUMAN_REVIEW",
    "APPEND_REFERENCE", "VALIDATE", "REPORT",
)
CONNECTORS = {
    "GitHub": "feature_branch_draft_pr_only",
    "Slack": "joined_public_project_channels_only",
    "Vercel_Boards": "read_threads_tasks_no_deploy",
    "Gmail": "project_scoped_search_no_send",
    "Outlook": "project_scoped_search_no_send",
    "Supabase": "no_project_observed_no_mutation",
    "Data": "no_dataset_supplied",
    "Binance": "read_only_no_trade",
    "Public_Equity": "research_only",
    "Booking_Trip_Skyscanner_Flight": "search_only_no_booking",
    "Spotify_Apple_Music": "not_biology_evidence_no_playlist_change",
    "Product_Design": "work_mode_required",
}
GUARDRAILS = (
    "ADD_MORE_NEVER_ERASE",
    "VERIFY_BEFORE_INTEGRATION",
    "UNKNOWN_SOURCE_HOLD",
    "PDPA_ZERO_STORE",
    "NO_DEFAULT_BRANCH_WRITES",
    "NO_AUTOMATIC_MERGE",
    "NO_PRIVATE_PAYLOAD_EXPORT",
    "NO_DATABASE_MUTATION",
    "NO_TRADE_OR_BOOKING",
    "NO_DEPLOYMENT",
    "NO_LIVE_SYNC",
)
GITHUB_INVENTORY_IDENTITIES = 178
GITHUB_FULL_AUDIT_COMPLETE = False
KNOWN_CANONICAL_ROOM_COUNT = 7
ACCOUNT_WIDE_ROLLOUT_COMPLETE = False
