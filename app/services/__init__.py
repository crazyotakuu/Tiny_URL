import string, hashlib

BASE62= string.digits+string.ascii_uppercase+string.ascii_lowercase

def encode_base62(num: int) -> str:
    """Encode a number into Base62 string."""
    if num == 0:
        return BASE62[0]
    
    base62 = []
    while num > 0:
        num, rem = divmod(num, 62)
        base62.append(BASE62[rem])
    
    return ''.join(reversed(base62))


def generate_short_url(long_url: str) -> str:
    """Generate a 7-char short URL using Base62 encoding."""
    # Step 1: Hash the URL for a deterministic integer
    hash_val = int(hashlib.md5(long_url.encode()).hexdigest(), 16)
    
    # Step 2: Encode into Base62
    base62_str = encode_base62(hash_val)
    
    # Step 3: Take the first 7 chars
    return base62_str[:7]
