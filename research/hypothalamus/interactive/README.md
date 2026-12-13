# Hypothalamus Interactive Network

A dependency-free, static browser interface for exploring the repository's qualitative hypothalamus graph.

## Run locally
From the repository root:

```bash
python -m http.server 8000
```

Open:

`http://localhost:8000/research/hypothalamus/interactive/`

The page loads `../NETWORK_MODEL.json` and does not upload user inputs or collect personal data.

## Interactions
- Select a node to inspect its description, evidence tag, incoming edges and outgoing edges.
- Filter by pathway or search node IDs/labels.
- Run an illustrative positive perturbation from the selected node and inspect normalized qualitative state values.
- Reset the graph to its initial state.

## Model boundary
This is a qualitative teaching visualization. The update coefficients and normalized states are illustrative, not physiological constants, neural firing rates, hormone concentrations, measured patient values or a validated predictive model. Edges may represent indirect or multisynaptic influence. No diagnosis, treatment or dosing use is supported.

## Data and privacy
The page is static and client-side. It loads the versioned-in-branch graph JSON from the same repository path. It does not connect to Gmail, Outlook, Spotify, Slack, Binance, travel services, Supabase, Vercel, Google Calendar or external health records.
