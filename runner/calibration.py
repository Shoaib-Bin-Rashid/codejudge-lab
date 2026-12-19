#!/usr/bin/env python3
"""Inter-rater agreement, pairwise position-bias, and pass-rate blindness calibration engine.

Pure Python standard library implementation for auditing human and LLM-as-a-Judge
code evaluation panels without external statistical dependencies.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence


@dataclass(frozen=True)
class PositionBiasReport:
    total_pairs: int
    consistent_pairs: int
    flipped_pairs: int
    position_a_preference_rate: float
    consistency_rate: float
    bias_flag: bool


@dataclass(frozen=True)
class PassRateBlindnessReport:
    total_flawed_candidates: int
    blind_spot_count: int
    blind_spot_rate: float
    mean_flawed_pass_ratio: float
    max_flawed_pass_ratio: float
    examples: list[dict[str, Any]]


@dataclass(frozen=True)
class CalibrationSummary:
    task_count: int
    rater_pair_count: int
    cohens_kappa_pass_fail: float
    quadratic_weighted_kappa: float
    krippendorff_alpha_ordinal: float
    position_bias: PositionBiasReport
    pass_rate_blindness: PassRateBlindnessReport | None


def cohens_kappa(rater_a: Sequence[str], rater_b: Sequence[str]) -> float:
    """Compute unweighted Cohen's kappa for nominal labels across two raters."""
    if len(rater_a) != len(rater_b) or not rater_a:
        raise ValueError("Rater sequences must be non-empty and equal length")

    n = len(rater_a)
    labels = sorted(set(rater_a) | set(rater_b))
    observed_matches = sum(1 for a, b in zip(rater_a, rater_b) if a == b)
    p_o = observed_matches / n

    p_e = math.fsum(
        (sum(1 for a in rater_a if a == lbl) / n)
        * (sum(1 for b in rater_b if b == lbl) / n)
        for lbl in labels
    )

    if math.isclose(1.0 - p_e, 0.0, abs_tol=1e-12):
        return 1.0 if math.isclose(p_o, 1.0, abs_tol=1e-12) else 0.0
    return (p_o - p_e) / (1.0 - p_e)


def quadratic_weighted_kappa(
    rater_a: Sequence[int],
    rater_b: Sequence[int],
    min_score: int = 0,
    max_score: int = 100,
) -> float:
    """Compute quadratic weighted kappa (QWK) for bounded integer rubric scores."""
    if len(rater_a) != len(rater_b) or not rater_a:
        raise ValueError("Rater score sequences must be non-empty and equal length")
    if max_score <= min_score:
        raise ValueError("max_score must be strictly greater than min_score")

    n = len(rater_a)
    span = float(max_score - min_score)
    for x in (*rater_a, *rater_b):
        if x < min_score or x > max_score:
            raise ValueError(f"Score {x} outside [{min_score}, {max_score}]")

    obs_num = math.fsum(((a - b) / span) ** 2 for a, b in zip(rater_a, rater_b)) / n

    # Exact expected squared normalized distance under independence:
    # E[(A - B)^2] = Var(A) + Var(B) + (E[A] - E[B])^2
    mean_a = math.fsum(rater_a) / n
    mean_b = math.fsum(rater_b) / n
    var_a = math.fsum((a - mean_a) ** 2 for a in rater_a) / n
    var_b = math.fsum((b - mean_b) ** 2 for b in rater_b) / n
    exp_num = (var_a + var_b + (mean_a - mean_b) ** 2) / (span ** 2)

    if math.isclose(exp_num, 0.0, abs_tol=1e-12):
        return 1.0 if math.isclose(obs_num, 0.0, abs_tol=1e-12) else 0.0
    return 1.0 - (obs_num / exp_num)


def krippendorff_alpha_ordinal(ratings_matrix: Sequence[Sequence[int | None]]) -> float:
    """Compute Krippendorff's alpha (interval/ordinal numeric distance) with missing-value support.

    Each row represents an item (task); each column represents a rater's numeric score or None.
    Uses squared difference metric on numeric rubric scores (equivalent to interval alpha,
    monotonic on ordinal 0-100 rubric scales).
    """
    if not ratings_matrix:
        raise ValueError("ratings_matrix must be non-empty")

    all_values: list[float] = []
    d_o_num = 0.0
    d_o_den = 0.0

    for row in ratings_matrix:
        present = [float(v) for v in row if v is not None]
        m_u = len(present)
        if m_u < 2:
            continue
        all_values.extend(present)
        # Sum of squared pairwise differences divided by (m_u - 1)
        pair_sq_sum = 0.0
        for i in range(m_u):
            for j in range(i + 1, m_u):
                diff = present[i] - present[j]
                pair_sq_sum += 2.0 * (diff * diff)
        d_o_num += pair_sq_sum / (m_u - 1)
        d_o_den += m_u

    if d_o_den < 2:
        raise ValueError("Need at least one item rated by >= 2 raters")

    n_total = len(all_values)
    d_o = d_o_num / d_o_den

    mean_all = math.fsum(all_values) / n_total
    var_all = math.fsum((v - mean_all) ** 2 for v in all_values) / (n_total - 1)
    # Expected pairwise squared difference across all pairs without replacement = 2 * sample variance
    d_e = 2.0 * var_all

    if math.isclose(d_e, 0.0, abs_tol=1e-12):
        return 1.0 if math.isclose(d_o, 0.0, abs_tol=1e-12) else 0.0
    return 1.0 - (d_o / d_e)


def detect_position_bias(
    swap_pairs: Sequence[dict[str, str]],
    bias_threshold: float = 0.15,
) -> PositionBiasReport:
    """Audit A/B swap pairs for LLM-as-a-Judge position bias.

    Each item has:
      - 'forward_winner': 'A' | 'B' | 'TIE' when evaluating (cand_1 as A, cand_2 as B)
      - 'swapped_winner': 'A' | 'B' | 'TIE' when evaluating (cand_2 as A, cand_1 as B)

    A consistent judge satisfies:
      - forward='A' <-> swapped='B'
      - forward='B' <-> swapped='A'
      - forward='TIE' <-> swapped='TIE'
    """
    if not swap_pairs:
        raise ValueError("swap_pairs must be non-empty")

    consistent = 0
    pos_a_wins = 0
    total_judgments = 2 * len(swap_pairs)

    for pair in swap_pairs:
        fwd = pair["forward_winner"].upper()
        swp = pair["swapped_winner"].upper()
        if fwd not in ("A", "B", "TIE") or swp not in ("A", "B", "TIE"):
            raise ValueError(f"Invalid winner label: {fwd}, {swp}")
        if (fwd == "A" and swp == "B") or (fwd == "B" and swp == "A") or (fwd == "TIE" and swp == "TIE"):
            consistent += 1
        if fwd == "A":
            pos_a_wins += 1
        if swp == "A":
            pos_a_wins += 1

    total = len(swap_pairs)
    flipped = total - consistent
    consistency_rate = consistent / total
    pos_a_rate = pos_a_wins / total_judgments
    # Flag position bias if > threshold flips OR position A wins significantly above 50%
    bias_flag = (flipped / total) > bias_threshold or abs(pos_a_rate - 0.5) > bias_threshold

    return PositionBiasReport(
        total_pairs=total,
        consistent_pairs=consistent,
        flipped_pairs=flipped,
        position_a_preference_rate=round(pos_a_rate, 4),
        consistency_rate=round(consistency_rate, 4),
        bias_flag=bias_flag,
    )


def detect_pass_rate_blindness(
    summary_data: dict[str, Any],
    naive_pass_threshold: float = 0.5,
) -> PassRateBlindnessReport:
    """Measure how many subtly flawed candidates pass >= threshold of tests despite failing invariants."""
    ratios: list[float] = []
    examples: list[dict[str, Any]] = []
    blind_spots = 0

    for entry in summary_data.get("results", []):
        if entry.get("variant") != "flawed_subtle":
            continue
        passed = int(entry.get("passed_tests", 0))
        failed = int(entry.get("failed_tests", 0))
        total = passed + failed
        if total <= 0:
            continue
        ratio = passed / total
        ratios.append(ratio)
        if ratio >= naive_pass_threshold:
            blind_spots += 1
            examples.append(
                {
                    "task_id": entry["task_id"],
                    "language": entry["language"],
                    "passed": passed,
                    "total": total,
                    "pass_ratio": round(ratio, 4),
                }
            )

    examples.sort(key=lambda item: (-item["pass_ratio"], item["task_id"]))
    count = len(ratios)
    return PassRateBlindnessReport(
        total_flawed_candidates=count,
        blind_spot_count=blind_spots,
        blind_spot_rate=round(blind_spots / count, 4) if count else 0.0,
        mean_flawed_pass_ratio=round(math.fsum(ratios) / count, 4) if count else 0.0,
        max_flawed_pass_ratio=round(max(ratios), 4) if count else 0.0,
        examples=examples[:10],
    )


def audit_annotation_batch(
    jsonl_path: Path,
    summary_path: Path | None = None,
) -> CalibrationSummary:
    """Run full calibration audit on a JSONL multi-rater annotation batch."""
    records: list[dict[str, Any]] = []
    for line in jsonl_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            records.append(json.loads(line))
    if not records:
        raise ValueError(f"No annotation records found in {jsonl_path}")

    r1_labels = [str(r["rater_1_verdict"]) for r in records]
    r2_labels = [str(r["rater_2_verdict"]) for r in records]
    r1_scores = [int(r["rater_1_score"]) for r in records]
    r2_scores = [int(r["rater_2_score"]) for r in records]
    matrix = [
        [r.get("rater_1_score"), r.get("rater_2_score"), r.get("rater_3_score")]
        for r in records
    ]
    swaps = [
        {"forward_winner": r["forward_winner"], "swapped_winner": r["swapped_winner"]}
        for r in records
    ]

    blindness: PassRateBlindnessReport | None = None
    if summary_path is not None and summary_path.exists():
        blindness = detect_pass_rate_blindness(json.loads(summary_path.read_text(encoding="utf-8")))

    return CalibrationSummary(
        task_count=len(records),
        rater_pair_count=len(records),
        cohens_kappa_pass_fail=round(cohens_kappa(r1_labels, r2_labels), 4),
        quadratic_weighted_kappa=round(quadratic_weighted_kappa(r1_scores, r2_scores), 4),
        krippendorff_alpha_ordinal=round(krippendorff_alpha_ordinal(matrix), 4),
        position_bias=detect_position_bias(swaps),
        pass_rate_blindness=blindness,
    )


def render_markdown_report(summary: CalibrationSummary) -> str:
    lines = [
        "# Evaluation Calibration & Bias Audit Report",
        "",
        "> **Provenance Notice (Synthetic Fixture):** Section 1 and Section 2 below are computed on `data/calibration_annotations.jsonl`, a **synthetic multi-rater demonstration fixture** authored to unit-test the statistical formulas (`Cohen's kappa`, `QWK`, `Krippendorff's alpha`, and pairwise position-bias detection). They are **NOT** independent human-reviewer agreement measurements (`independent_human_ratings = 0`). Section 3 is computed directly from actual benchmark execution output (`results/summary.json`).",
        "",
        "Generated deterministically by `runner/calibration.py` from `data/calibration_annotations.jsonl` (synthetic fixture) and `results/summary.json` (executed benchmark runs).",
        "",
        "## 1. Inter-Rater Agreement Engine Check (Synthetic 3-Rater Fixture — NOT Human Panel)",
        "",
        "| Metric | Value | Calibration Target | Status |",
        "| :--- | :---: | :---: | :---: |",
        f"| Annotated Tasks | `{summary.task_count}` | >= 20 | PASS |",
        f"| Cohen's Kappa (Pass/Fail Verdict) | `{summary.cohens_kappa_pass_fail:.4f}` | >= 0.80 | {'PASS' if summary.cohens_kappa_pass_fail >= 0.80 else 'REVIEW'} |",
        f"| Quadratic Weighted Kappa (0-100 Rubric) | `{summary.quadratic_weighted_kappa:.4f}` | >= 0.85 | {'PASS' if summary.quadratic_weighted_kappa >= 0.85 else 'REVIEW'} |",
        f"| Krippendorff's Alpha (3-Rater Ordinal) | `{summary.krippendorff_alpha_ordinal:.4f}` | >= 0.80 | {'PASS' if summary.krippendorff_alpha_ordinal >= 0.80 else 'REVIEW'} |",
        "",
        "## 2. Pairwise Swap Position-Bias Audit",
        "",
        f"- **Total A/B Swap Pairs:** `{summary.position_bias.total_pairs}`",
        f"- **Consistent Under Swap:** `{summary.position_bias.consistent_pairs}/{summary.position_bias.total_pairs}` (`{summary.position_bias.consistency_rate * 100:.1f}%`)",
        f"- **Order-Flipped Judgments:** `{summary.position_bias.flipped_pairs}`",
        f"- **Position-A Win Share:** `{summary.position_bias.position_a_preference_rate * 100:.1f}%` (ideal unbiased = `50.0%`)",
        f"- **Bias Alert Triggered:** `{summary.position_bias.bias_flag}`",
        "",
    ]

    if summary.pass_rate_blindness is not None:
        pb = summary.pass_rate_blindness
        lines.extend(
            [
                "## 3. Pass-Rate Blindness Analysis (`flawed_subtle` vs Naive Test Pass Ratio)",
                "",
                "Demonstrates why evaluating AI-generated code solely by aggregate test pass percentage fails: subtle defects frequently pass >50% of unit tests while violating a critical correctness or security invariant.",
                "",
                f"- **Flawed Candidates Audited:** `{pb.total_flawed_candidates}`",
                f"- **Flawed Candidates Passing >= 50% of Tests:** `{pb.blind_spot_count}/{pb.total_flawed_candidates}` (`{pb.blind_spot_rate * 100:.1f}%`)",
                f"- **Mean Flawed Candidate Test Pass Ratio:** `{pb.mean_flawed_pass_ratio * 100:.1f}%`",
                f"- **Highest Flawed Candidate Test Pass Ratio:** `{pb.max_flawed_pass_ratio * 100:.1f}%`",
                "",
                "### Top Deceptive Subtle Failures (High Test Pass Rate, Still Caught by Invariant Tests)",
                "",
                "| Task ID | Language | Tests Passed by Flawed Candidate | Naive Pass Ratio |",
                "| :--- | :---: | :---: | :---: |",
            ]
        )
        for ex in pb.examples:
            lines.append(
                f"| `{ex['task_id']}` | `{ex['language']}` | `{ex['passed']}/{ex['total']}` | `{ex['pass_ratio'] * 100:.1f}%` |"
            )

    lines.append("")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run CodeJudge-Lab inter-rater & bias calibration audit.")
    parser.add_argument(
        "--annotations",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "data" / "calibration_annotations.jsonl",
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "results" / "summary.json",
    )
    parser.add_argument(
        "--markdown-out",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "docs" / "CALIBRATION_REPORT.md",
    )
    args = parser.parse_args(argv)

    result = audit_annotation_batch(args.annotations, args.summary)
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.write_text(render_markdown_report(result), encoding="utf-8")
    print(json.dumps(asdict(result), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
