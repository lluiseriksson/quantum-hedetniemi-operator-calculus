import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_quantum_hedetniemi as vqh


def test_ast_zero_floats():
    res = vqh.ast_audit_zero_floats(ROOT / "scripts" / "verify_quantum_hedetniemi.py")
    assert res["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["forbidden_imports"] == []


def test_golay_analytic_all_c():
    res = vqh.verify_golay_f1024_and_all_c_analytic()
    assert res["golay_S2_size"] == 232
    assert res["golay_S3_size"] == 792
    assert res["min_poly_verified_all_1024"] is True
    assert res["sharpest_analytic_c"] == 1352
    assert res["analytic_all_c_threshold"] == 1358
    assert res["f1024_only_all_c_threshold"] == 1538


def test_tardif_c4_family():
    res = vqh.verify_tardif_c4_family()
    assert res["k=1"] == {"vertices": 13, "edges": 34, "proper_5_coloring_verified": True, "exact_2fold_8coloring_verified": True}
    assert res["k=2"] == {"vertices": 27, "edges": 76, "proper_5_coloring_verified": True, "exact_2fold_8coloring_verified": True}
    assert res["k=3"] == {"vertices": 55, "edges": 160, "proper_5_coloring_verified": True, "exact_2fold_8coloring_verified": True}
    assert res["h13_exact_2fold_8coloring_verified"] is True
    assert res["h27_exact_hom_to_K4_Omega9_K4"]["all_76_edges_verified"] is True


def test_wrochna_h30_and_h1():
    res = vqh.verify_wrochna_h30_and_h1()
    assert res["h1_2fold_10coloring_verified"] is True
    assert res["omega7_k6_vertices"] == 4686
    assert res["omega7_k6_edges"] == 36015
    assert res["h30_vertices"] == 30
    assert res["h30_induced_edges"] == 153
    assert res["h30_proper_6coloring_verified"] is True
    assert res["h30_exact_3fold_15coloring_verified"] is True


def test_polar_stability_constants():
    res = vqh.verify_polar_stability_constants()
    assert res["all_exact_rational_proofs_verified"] is True
    assert res["gamma_H13"] == "1/324"
    assert res["gamma_H1"] == "1/105000"
    assert res["gamma_H27"] == "1/105000"
    assert res["gamma_H30"] == "1/4700000"
    assert res["gamma_H55"] == "1/6800000000"


def test_deterministic_master_sha256():
    cert_path = ROOT / "data" / "quantum_hedetniemi_certificates.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    sha = data.pop("master_sha256")
    canon = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canon).hexdigest() == sha
