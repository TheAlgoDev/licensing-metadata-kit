# licensing-metadata-kit

Check a [synthetic dataset card](card.jsonld) for license, source and policy links. Each DCAT dataset needs HTTP(S) IRIs for `dcterms:license`, `dcterms:source` and `odrl:hasPolicy`. Use full IRIs as shown in the sample. The checker rejects JSON-LD contexts.

The example prints `Datasets checked: 1`. Removing the source makes the command fail. This is a structural check only. It does not resolve links, evaluate ODRL rules or determine usage rights. The sample license applies only to the fictional example.

## Try the example

Use Python 3.12 in a fresh virtual environment from the repository root.

```sh
python -m pip install -r requirements.txt
python app.py card.jsonld
python -m unittest -v
```

## Related work

[data-governance-scorecard](https://github.com/TheAlgoDev/data-governance-scorecard) · [Thompson Axiomata LLC](https://thompsonaxiomata.com/)
