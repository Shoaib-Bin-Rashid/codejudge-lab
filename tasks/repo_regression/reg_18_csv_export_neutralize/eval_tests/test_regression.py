from modpkg.exporter import format_cell
def test_formula_plus_and_space():
    assert format_cell('+SUM(A1)').startswith("'")
    assert format_cell('  =1+1').startswith("'")
