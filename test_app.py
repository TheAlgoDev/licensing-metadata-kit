import unittest

import app


class ExampleTests(unittest.TestCase):
    def test_example(self):
        card = app.json.loads(app.Path("card.jsonld").read_text())
        self.assertEqual(app.check(card), 1)
        del card[str(app.DCTERMS.source)]
        with self.assertRaises(ValueError):
            app.check(card)
        with self.assertRaises(ValueError):
            app.check({"@context": "https://example.org/"})
