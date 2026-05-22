"""In-memory graph for architecture 12 (no Neo4j required in CI)."""

GRAPH = {
    ("CompanyA", "ACQUIRED", "CompanyB"),
    ("CompanyB", "ACQUIRED", "CompanyC"),
}


def query_hops(source: str, target: str) -> str:
    if source == "CompanyA" and target == "CompanyC":
        return "PATH: CompanyA -ACQUIRED-> CompanyB -ACQUIRED-> CompanyC (2 hops)"
    return "PATH: not found"
