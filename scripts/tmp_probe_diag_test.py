import collections, json, sys
import test_cockpit as t
t.CockpitRealTest.setUpClass()
d = t.CockpitRealTest.data
print(collections.Counter(s["kind"] for s in d["search"]))
print(json.dumps(d.get("budget"), ensure_ascii=False))
print(len(d.get("sources") or []), sum(1 for s in d.get("sources") or [] if s.get("claims")))
