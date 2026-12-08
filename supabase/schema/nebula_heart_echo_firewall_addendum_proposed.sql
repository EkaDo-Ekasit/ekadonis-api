-- NEBULA Heart & Time Symphony: proposed species-firewall constraints
-- DESIGN ONLY. NOT APPLIED TO ANY SUPABASE PROJECT.
-- Review with schema owner and test against existing rows before migration.

create or replace function public.n001_validate_cross_link_species()
returns trigger
language plpgsql
as $$
declare
  src_taxid text;
  dst_taxid text;
begin
  select organism_taxid into src_taxid
  from public.n001_bio_nodes where node_id = new.source_node;
  select organism_taxid into dst_taxid
  from public.n001_bio_nodes where node_id = new.target_node;

  if src_taxid is null or dst_taxid is null then
    raise exception 'Species firewall: both endpoint nodes require organism_taxid';
  end if;

  if src_taxid <> dst_taxid
     and new.relation_type not in ('ORTHOLOGY', 'HYPOTHESIS') then
    raise exception 'Species firewall: cross-species edge must be ORTHOLOGY or HYPOTHESIS';
  end if;

  if new.organism_taxid is not null
     and src_taxid = dst_taxid
     and new.organism_taxid <> src_taxid then
    raise exception 'Edge organism_taxid must match endpoint organism_taxid';
  end if;

  return new;
end;
$$;

drop trigger if exists n001_cross_link_species_guard on public.n001_cross_links;
create trigger n001_cross_link_species_guard
before insert or update on public.n001_cross_links
for each row execute function public.n001_validate_cross_link_species();

-- NOTE: This trigger enforces taxonomic separation for graph edges only.
-- It does not validate biological truth, orthology, genome assembly, or coordinates.
-- Nucleotide-level feature validation remains a separate, evidence-backed pipeline.
