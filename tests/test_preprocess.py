from preprocess import clean_text

def test_url_masked():
    assert "<url>" in clean_text("visit http://evil.com/login now")

def test_email_masked():
    out = clean_text("write to admin@bank.com")
    assert "<email>" in out and "@" not in out

def test_numbers_masked():
    assert clean_text("within 24 hours") == "within <num> hours"

def test_html_stripped_and_lowercased():
    assert clean_text("<b>URGENT</b>") == "urgent"

def test_empty_input():
    assert clean_text("") == ""
    assert clean_text(None) == ""
    assert clean_text(float("nan")) == ""