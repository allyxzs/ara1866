import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from airports_atlas.core import DATASET, analyze, chart_svg, demo, recommended_connection
from airports_atlas.web import PAGE
from airports_atlas.server import Handler
from http.server import ThreadingHTTPServer
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_sorted_complete(self):
        d = demo(); self.assertEqual(d["summary"]["count"], 10)
        vals = [i["value"] for i in d["items"]]; self.assertEqual(vals, sorted(vals, reverse=True))
    def test_filter(self):
        r = analyze(DATASET, 75, "all")
        self.assertTrue(all(i["value"] >= 75 for i in r["items"]))
        k = analyze(DATASET, 0, "americas")
        self.assertTrue(k["items"] and all(i["kind"] == "americas" for i in k["items"]))
    def test_insight_and_connection(self):
        self.assertEqual(demo()["summary"]["insight"], 65)
        self.assertEqual(recommended_connection({"aux": 1}), 45)
        self.assertEqual(recommended_connection({"aux": 4}), 105)
    def test_shares_and_empty(self):
        self.assertAlmostEqual(sum(i["share_pct"] for i in demo()["items"]), 100, delta=0.2)
        self.assertEqual(analyze(DATASET, 1e9)["summary"]["count"], 0)
    def test_chart_matches_file(self):
        self.assertEqual(chart_svg(), chart_svg())
        with open(os.path.join(ROOT, "assets/grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), chart_svg())
    def test_i18n_page(self):
        for s in ('"en":', '"pt":', '"es":', "localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(s, PAGE)
        for key in ("title", "slogan", "explore", "results", "footer", "extrasTitle"):
            self.assertGreaterEqual(PAGE.count(f'"{key}":'), 3, key)
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                t = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, t)
    def test_api(self):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        try:
            h = json.load(urllib.request.urlopen(base + "/api/health"))
            self.assertTrue(h["ok"]); self.assertEqual(h["agente"], "ara1866")
            d = json.load(urllib.request.urlopen(base + "/api/demo"))
            self.assertGreater(d["summary"]["count"], 0)
            req = urllib.request.Request(base + "/api/plan",
                data=json.dumps({"threshold": 75, "kind": "all"}).encode(),
                headers={"Content-Type": "application/json"})
            p = json.load(urllib.request.urlopen(req))
            self.assertTrue(all(i["value"] >= 75 for i in p["items"]))
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
