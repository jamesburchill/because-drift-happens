"""Point only the reviewed framework pages to their counterparts in The Vault."""

VAULT = "https://vault.jamesburchill.com/because-drift-happens/"
PAGES = {
    "",
    "architecture-patterns/",
    "coherence/",
    "control-planes/",
    "diagrams/",
    "diagrams/placeholders/",
    "doctrine/",
    "drift/",
    "examples/",
    "examples/business-commitment-example/",
    "examples/drift-signal-example/",
    "examples/governance-checkpoint-example/",
    "examples/runtime-intervention-example/",
    "failure-patterns/",
    "federation/",
    "glossary/",
    "governance/",
    "guided-exercise/",
    "intervention/",
    "manifesto/",
    "observability/",
    "principles/",
    "reading-map/",
    "rfcs/",
    "rfcs/0001-framework-scope/",
}


def on_page_context(context, *, page, **kwargs):
    if page.url in PAGES:
        page.canonical_url = VAULT + page.url
        context["vault_url"] = page.canonical_url
    return context
