def is_palindrome(s: str) -> bool:
    """
    Mengembalikan True jika string s merupakan palindrome,
    dengan mengabaikan spasi dan perbedaan huruf besar/kecil.
    """
    # Buang karakter non-alfanumerik dan jadikan lowercase
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
