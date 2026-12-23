import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

from rdflib import DCAT, DCTERMS, Graph, ODRL2, RDF, URIRef


def check(card):
    def inspect(value):
        if isinstance(value, dict):
            if "@context" in value:
                raise ValueError("Use full IRIs without JSON-LD contexts")
            for item in value.values():
                inspect(item)
        elif isinstance(value, list):
            for item in value:
                inspect(item)

    inspect(card)
    graph = Graph().parse(data=json.dumps(card), format="json-ld")
    datasets = set(graph.subjects(RDF.type, DCAT.Dataset))
    if not datasets:
        raise ValueError("Missing DCAT dataset")
    for dataset in datasets:
        for field in (DCTERMS.license, DCTERMS.source, ODRL2.hasPolicy):
            links = list(graph.objects(dataset, field))
            if not links or any(not isinstance(link, URIRef) or
                                urlsplit(link).scheme not in ("https", "http") or
                                not urlsplit(link).hostname for link in links):
                raise ValueError(f"Expected HTTP(S) links for {field}")
    return len(datasets)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python app.py CARD.jsonld")
    card = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(f"Datasets checked: {check(card)}")
