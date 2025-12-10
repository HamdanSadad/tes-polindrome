from palindrome import is_palindrome

def test_palindrome_kata_sederhana():
    assert is_palindrome("radar") is True

def test_palindrome_kalimat_dengan_spasi():
    assert is_palindrome("Kasur ini rusak") is True

def test_bukan_palindrome():
    assert is_palindrome("hello") is False
