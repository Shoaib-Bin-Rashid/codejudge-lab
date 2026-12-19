from pkg.calibration import summarize_probabilities

def test_constant_non_dyadic_probabilities_exact_zero_std():
    res = summarize_probabilities([0.05] * 50)
    assert res['std'] == 0.0
    assert res['collapsed'] is True
    res2 = summarize_probabilities([0.1] * 100)
    assert res2['std'] == 0.0
    assert res2['collapsed'] is True

def test_genuine_tiny_variance_not_erased():
    res = summarize_probabilities([0.5, 0.5 + 1e-7])
    assert res['std'] > 0.0
    assert res['collapsed'] is False
