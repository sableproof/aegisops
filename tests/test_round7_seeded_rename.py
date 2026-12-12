import importlib.util, os, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_seeded_generator_expected_misses_only():
    gen = _load("seeded_gen", "benchmarks/seeded-recall/generator.py")
    out = gen.main(40)
    assert out["n"] == 40 and out["surfaced"] == 32
    assert {m["auth"] for m in out["misses"]} == {
        "validate", "ensureSession"}
    assert out["controls_false_candidates"] == 0


def test_rename_dry_run_plan():
    ren = _load("rename_bp", "scripts/rename_to_bolaproof.py")
    hits = ren.plan()
    assert hits and all("demo-data" not in p for p, _ in hits)
