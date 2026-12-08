-- NEBULA Heart & Time Symphony — proposed schema only
-- NOT APPLIED to Supabase. Review and approve before any migration.
create extension if not exists pgcrypto;

create table if not exists public.n001_sources (
  source_id uuid primary key default gen_random_uuid(),
  accession text, title text not null, source_url text,
  organism_taxid text, organism_name text, assay text,
  developmental_stage text, tissue text, genome_assembly text,
  evidence_class text not null check (evidence_class in
    ('USER_REPORTED','SOURCE_VERIFIED','REPOSITORY_OBSERVED','PROPOSED','HOLD','UNKNOWN')),
  retrieved_at timestamptz, source_event_at timestamptz,
  checksum_algorithm text, checksum_value text, notes text,
  created_at timestamptz not null default now()
);

create table if not exists public.n001_bio_nodes (
  node_id uuid primary key default gen_random_uuid(),
  stable_key text not null unique, label text not null, node_type text not null,
  organism_taxid text, organism_name text, developmental_stage text,
  tissue_compartment text, source_id uuid references public.n001_sources(source_id),
  evidence_class text not null check (evidence_class in
    ('USER_REPORTED','SOURCE_VERIFIED','REPOSITORY_OBSERVED','PROPOSED','HOLD','UNKNOWN')),
  created_at timestamptz not null default now()
);

create table if not exists public.n001_cross_links (
  edge_id uuid primary key default gen_random_uuid(),
  source_node uuid not null references public.n001_bio_nodes(node_id),
  target_node uuid not null references public.n001_bio_nodes(node_id),
  relation_type text not null check (relation_type in
    ('DIRECT_LINEAGE','SPATIAL_ASSOCIATION','TRANSCRIPTIONAL_SIMILARITY',
     'TEMPORAL_ASSOCIATION','REGULATORY_CANDIDATE','PERTURBATION_SUPPORTED',
     'ORTHOLOGY','HYPOTHESIS')),
  evidence_class text not null check (evidence_class in
    ('USER_REPORTED','SOURCE_VERIFIED','REPOSITORY_OBSERVED','PROPOSED','HOLD','UNKNOWN')),
  source_id uuid references public.n001_sources(source_id),
  organism_taxid text, developmental_stage text, assay text,
  confidence_basis text, hold_reason text,
  created_at timestamptz not null default now(),
  check (source_node <> target_node)
);

create table if not exists public.n001_genomic_features (
  feature_id uuid primary key default gen_random_uuid(),
  stable_feature_key text not null,
  feature_type text not null check (feature_type in ('GENE','ENHANCER','ATAC_PEAK','CHIP_PEAK','OTHER')),
  organism_taxid text not null, genome_assembly text not null,
  reference_fasta_checksum text, chromosome text not null,
  start_pos bigint not null check (start_pos >= 0),
  end_pos bigint not null check (end_pos > start_pos),
  strand text check (strand in ('+','-','.')),
  coordinate_convention text not null check (coordinate_convention in
    ('BED_0_BASED_HALF_OPEN','ONE_BASED_CLOSED')),
  summit_pos bigint, gene_annotation_release text,
  transcript_id text, tss_id text, assay text not null,
  sample_id text, replicate text, developmental_stage text, tissue text,
  source_id uuid references public.n001_sources(source_id),
  verification_status text not null default 'HOLD' check (verification_status in
    ('VERIFIED','CANDIDATE','HOLD','REJECTED')),
  qc_receipt jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  unique (stable_feature_key, organism_taxid, genome_assembly),
  check (summit_pos is null or (summit_pos >= start_pos and summit_pos < end_pos))
);

create table if not exists public.n001_echo_events (
  event_id uuid primary key default gen_random_uuid(),
  idempotency_key text not null unique, event_type text not null,
  event_time timestamptz not null, ingested_at timestamptz not null default now(),
  timezone_name text not null default 'Asia/Bangkok',
  source_id uuid references public.n001_sources(source_id),
  payload jsonb not null default '{}'::jsonb,
  evidence_class text not null check (evidence_class in
    ('USER_REPORTED','SOURCE_VERIFIED','REPOSITORY_OBSERVED','PROPOSED','HOLD','UNKNOWN')),
  hold_reason text
);

create table if not exists public.n001_action_receipts (
  receipt_id uuid primary key default gen_random_uuid(),
  provider text not null, action_type text not null, destination text,
  requested_at timestamptz not null default now(), completed_at timestamptz,
  status text not null check (status in
    ('PROPOSED','PERMISSION_PENDING','SUCCEEDED','FAILED','HOLD')),
  external_reference text, evidence jsonb not null default '{}'::jsonb
);

create index if not exists n001_sources_accession_idx on public.n001_sources(accession);
create index if not exists n001_nodes_organism_idx on public.n001_bio_nodes(organism_taxid);
create index if not exists n001_links_source_idx on public.n001_cross_links(source_node);
create index if not exists n001_links_target_idx on public.n001_cross_links(target_node);
create index if not exists n001_features_locus_idx on public.n001_genomic_features
  (organism_taxid, genome_assembly, chromosome, start_pos, end_pos);
create index if not exists n001_events_order_idx on public.n001_echo_events
  (event_time, ingested_at, event_id);

-- Enable RLS and define least-privilege policies only after auth/role model review.
-- Do not expose these tables publicly or load identifiable human genomic data
-- without an approved privacy and access-control plan.
