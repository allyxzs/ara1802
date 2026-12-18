import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from metro_planner.core import demo_request, plan_route
from metro_planner.grafico import grafico_svg
from metro_planner.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestRoute(unittest.TestCase):
    def test_demo_fastest_via_hospital(self):
        res = plan_route(demo_request())
        self.assertEqual(res["stations"], ["Porto", "Central", "Estádio", "Hospital", "Campus"])
        self.assertEqual(res["total_min"], 16.0)  # ride 12 + transfer 4
        self.assertEqual(res["transfers"], 1)
        self.assertEqual([l["line"] for l in res["legs"]], ["Blue", "Green"])

    def test_transfer_penalty_changes_choice(self):
        req = demo_request()
        req["destination"] = "Parque"
        cheap = plan_route(req)
        req["transfer_min"] = 60
        pricey = plan_route(req)
        self.assertLessEqual(cheap["total_min"], pricey["total_min"])

    def test_direct_no_transfer(self):
        req = demo_request()
        req["origin"], req["destination"] = "Porto", "Aeroporto"
        res = plan_route(req)
        self.assertEqual(res["transfers"], 0)
        self.assertEqual(res["total_min"], 16.0)

    def test_errors(self):
        req = demo_request()
        req["destination"] = "Nowhere"
        with self.assertRaises(ValueError):
            plan_route(req)
        req = demo_request()
        req["origin"] = req["destination"]
        with self.assertRaises(ValueError):
            plan_route(req)

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo", "metro.json"), encoding="utf-8") as fh:
            self.assertEqual(plan_route(json.load(fh))["total_min"], 16.0)

    def test_grafico_deterministic(self):
        res = plan_route(demo_request())
        self.assertEqual(grafico_svg(res), grafico_svg(res))


class TestTrilingual(unittest.TestCase):
    def test_selector_and_storage(self):
        for frag in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "ara1802-lang", '"en":{', '"pt":{', '"es":{']:
            self.assertIn(frag, PAGE)

    def test_keys_in_all_languages(self):
        seg = PAGE.split("const I18N=")[1].split(";\nlet lang")[0]
        for key in ['title', 'subtitle', 'hero', 'route', 'best', 'total', 'minutes', 'ride', 'transfertime', 'transfers', 'stations', 'leg', 'from', 'to', 'try', 'tryhint', 'run', 'ok', 'err', 'limits']:
            self.assertEqual(seg.count('"' + key + '":'), 3, key)

    def test_readmes_linked(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(link, txt, f + " missing " + link)


if __name__ == "__main__":
    unittest.main()
