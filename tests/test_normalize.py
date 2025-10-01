
from gaia_agent.tools.utils import normalize_answer

def test_strip_quotes():
    assert normalize_answer('"Paris"') == "Paris"
    assert normalize_answer("'Paris'") == "Paris"

def test_trailing_punct():
    assert normalize_answer("Paris.") == "Paris"
    assert normalize_answer("Yes!") == "Yes"

def test_spaces():
    assert normalize_answer("  New   York  ") == "New York"
