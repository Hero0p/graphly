from typing import List, Dict
from rapidfuzz import process, fuzz
from app.schemas import Entity, Relation, ExtractionResult

def resolve_entities(result: ExtractionResult, threshold: int = 90) -> ExtractionResult:
    """
    Resolves entity aliases using fuzzy matching.
    Returns a new ExtractionResult with canonical entity names and updated relations.
    """
    if not result.entities:
        return result

    # 1. Group entities by type to only merge same-type entities (e.g. don't merge 'Apple' (ORG) with 'Apple' (FRUIT) if types differ, 
    # though strict string matching might merge them if we disregard type. 
    # For simplicity/robustness, we'll process all names, but ideally we respect types.
    # Let's simple-case: unify based on name similarity regardless of type for now, or per type.
    # User requirement: "Resolve entity aliases using fuzzy matching"
    
    # We will compute a canonical map: {original_name: canonical_name}
    entities_by_type: Dict[str, List[str]] = {}
    type_map: Dict[str, str] = {} # name -> type (last seen)

    for e in result.entities:
        if e.type not in entities_by_type:
            entities_by_type[e.type] = []
        entities_by_type[e.type].append(e.name)
        type_map[e.name] = e.type # Keep track of type

    canonical_map: Dict[str, str] = {}

    for ent_type, names in entities_by_type.items():
        # Deduplicate exact matches first
        unique_names = list(set(names))
        
        # Simple clustering: Greedy approach
        # Sort by length (descending) to prefer longer names as canonical (e.g. "Google Inc." over "Google")
        unique_names.sort(key=len, reverse=True)
        
        resolved: List[str] = []
        
        for name in unique_names:
            # Check if this name matches any already resolved canonical name
            match = process.extractOne(name, resolved, scorer=fuzz.token_sort_ratio, score_cutoff=threshold)
            
            if match:
                canonical = match[0]
                canonical_map[name] = canonical
            else:
                resolution = name
                resolved.append(resolution)
                canonical_map[name] = resolution

    # 2. Reconstruct Entities
    resolved_entities_dict = {}
    for e in result.entities:
        # If type was processed, use canonical, else keep original (fallback)
        if e.type in entities_by_type:
            canon = canonical_map.get(e.name, e.name)
            # Update/Overwrite to ensure we have one entry per canonical name
            # We preserve the type of the canonical entry (or the latest encountered)
            resolved_entities_dict[canon] = Entity(name=canon, type=e.type)
        else:
            resolved_entities_dict[e.name] = e
            
    # 3. Reconstruct Relations
    resolved_relations = []
    for r in result.relations:
        # Check canonicals, fallback to original
        source_canon = canonical_map.get(r.source, r.source) if r.source in canonical_map or r.source in type_map else r.source
        target_canon = canonical_map.get(r.target, r.target) if r.target in canonical_map or r.target in type_map else r.target
        
        # Find canonical via simple lookup across all types if not found specific
        # (This handles cases where relation entities might strictly not be in the entity list if LLM hallucinated a relation with new entities)
        # We'll do a second pass lookup if needed, but for now simple replacement.
        
        if source_canon != target_canon: # Avoid self-loops if they collapsed
             resolved_relations.append(Relation(
                 source=source_canon,
                 target=target_canon,
                 relationship=r.relationship
             ))

    return ExtractionResult(
        entities=list(resolved_entities_dict.values()),
        relations=resolved_relations
    )
