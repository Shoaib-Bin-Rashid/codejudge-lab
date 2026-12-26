"""Unit tests for the agreement statistics and position-swap check in runner/calibration.py."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "runner"))

import calibration  # noqa: E402


def test_cohens_kappa_perfect_agreement():
    assert calibration.cohens_kappa(["PASS", "FAIL", "PASS", "FAIL"], ["PASS", "FAIL", "PASS", "FAIL"]) == pytest.approx(1.0)


def test_cohens_kappa_chance_level():
    # 50/50 balanced independent raters -> kappa == 0.0
    a = ["PASS", "PASS", "FAIL", "FAIL"]
    b = ["PASS", "FAIL", "PASS", "FAIL"]
    assert calibration.cohens_kappa(a, b) == pytest.approx(0.0)


def test_cohens_kappa_known_analytical_value():
    # 9/10 agree: (4,1;0,5) -> p_o=0.9, p_e=0.4*0.5+0.6*0.5=0.5 -> kappa=0.8
    a = ["PASS"] * 4 + ["FAIL"] * 6
    b = ["PASS"] * 5 + ["FAIL"] * 5
    assert calibration.cohens_kappa(a, b) == pytest.approx(0.8)


def test_cohens_kappa_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        calibration.cohens_kappa(["PASS"], ["PASS", "FAIL"])


def test_qwk_perfect_and_near_agreement():
    assert calibration.quadratic_weighted_kappa([10, 50, 90], [10, 50, 90]) == pytest.approx(1.0)
    qwk = calibration.quadratic_weighted_kappa([20, 40, 80, 95], [22, 38, 82, 93])
    assert 0.98 < qwk < 1.0


def test_qwk_penalizes_large_disagreement_more_than_small():
    small_err = calibration.quadratic_weighted_kappa([10, 50, 90], [15, 50, 85])
    large_err = calibration.quadratic_weighted_kappa([10, 50, 90], [90, 50, 10])
    assert small_err > 0.95
    assert large_err < 0.0


def test_qwk_bounds_validation():
    with pytest.raises(ValueError):
        calibration.quadratic_weighted_kappa([101], [50])


def test_krippendorff_alpha_perfect_and_missing_values():
    matrix = [
        [20, 20, None],
        [50, 50, 50],
        [90, None, 90],
        [35, 35, 35],
    ]
    assert calibration.krippendorff_alpha_ordinal(matrix) == pytest.approx(1.0)


def test_krippendorff_alpha_high_agreement_with_minor_noise():
    matrix = [
        [20, 22, 19],
        [45, 44, 47],
        [92, 90, 94],
        [15, 17, 16],
    ]
    alpha = calibration.krippendorff_alpha_ordinal(matrix)
    assert 0.98 < alpha < 1.0


def test_krippendorff_alpha_requires_paired_items():
    with pytest.raises(ValueError):
        calibration.krippendorff_alpha_ordinal([[50, None], [None, 80]])


def test_position_bias_unbiased_judge():
    swaps = [
        {"forward_winner": "A", "swapped_winner": "B"},
        {"forward_winner": "B", "swapped_winner": "A"},
        {"forward_winner": "TIE", "swapped_winner": "TIE"},
        {"forward_winner": "A", "swapped_winner": "B"},
    ]
    rep = calibration.detect_position_bias(swaps)
    assert rep.consistent_pairs == 4
    assert rep.flipped_pairs == 0
    assert rep.consistency_rate == 1.0
    assert rep.position_a_preference_rate == pytest.approx(0.375)
    assert rep.bias_flag is False


def test_position_bias_detects_first_position_preference():
    swaps = [
        {"forward_winner": "A", "swapped_winner": "A"},
        {"forward_winner": "A", "swapped_winner": "A"},
        {"forward_winner": "A", "swapped_winner": "A"},
        {"forward_winner": "B", "swapped_winner": "A"},
    ]
    rep = calibration.detect_position_bias(swaps)
    assert rep.flipped_pairs == 3
    assert rep.position_a_preference_rate == pytest.approx(0.875)
    assert rep.bias_flag is True


def test_pass_rate_blindness_metrics():
    fake_summary = {
        "results": [
            {"task_id": "t1", "language": "python", "variant": "flawed_subtle", "passed_tests": 7, "failed_tests": 1},
            {"task_id": "t2", "language": "cpp", "variant": "flawed_subtle", "passed_tests": 2, "failed_tests": 6},
            {"task_id": "t3", "language": "typescript", "variant": "flawed_subtle", "passed_tests": 5, "failed_tests": 3},
            {"task_id": "t3", "language": "typescript", "variant": "reference", "passed_tests": 8, "failed_tests": 0},
        ]
    }
    rep = calibration.detect_pass_rate_blindness(fake_summary)
    assert rep.total_flawed_candidates == 3
    assert rep.blind_spot_count == 2
    assert rep.max_flawed_pass_ratio == pytest.approx(0.875)
    assert rep.examples[0]["task_id"] == "t1"


def test_batch_audit_on_repo_dataset_and_markdown_render(tmp_path: Path):
    annotations = REPO_ROOT / "data" / "calibration_annotations.jsonl"
    summary = REPO_ROOT / "results" / "summary.json"
    res = calibration.audit_annotation_batch(annotations, summary)
    assert res.task_count == 20
    assert res.cohens_kappa_pass_fail >= 0.85
    assert res.quadratic_weighted_kappa >= 0.95
    assert res.krippendorff_alpha_ordinal >= 0.95
    assert res.position_bias.consistency_rate == pytest.approx(0.95)
    assert res.position_bias.bias_flag is False
    assert res.pass_rate_blindness is not None
    assert res.pass_rate_blindness.total_flawed_candidates >= 45

    md = calibration.render_markdown_report(res)
    assert "not measurements of human reviewers" in md
    assert "Share of tests passed by the deliberately flawed solutions" in md

    out_md = tmp_path / "cal.md"
    assert calibration.main(["--annotations", str(annotations), "--summary", str(summary), "--markdown-out", str(out_md)]) == 0
    assert out_md.exists()
    assert math.isfinite(res.cohens_kappa_pass_fail)
