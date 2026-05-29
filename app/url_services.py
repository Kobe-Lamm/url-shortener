# Import dependencies:
import string, random
import time

# Import repository:
from url_repository import get_url, save_url, update_click

# Generate a random short code:
def generate_code(length = 6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# Get mapping:
def get_mapping_services( short_url ):
    url_link = get_url(short_url)
    if not url_link:
        return None
    current_time = int(time.time()) 
    if current_time > url_link["created_at"] + url_link["expires_in_seconds"]:
        return None
    update_click( short_url )
    return url_link["original_url"]

def get_click_counts( short_url ):
    url_link = get_url(short_url)
    if not url_link:
        return None
    return {
        "original_url": url_link["original_url"],
        "created_at": url_link["created_at"],
        "clicks": url_link["clicks"]
    }

# Store mapping:
def store_mapping_services( long_url ):
    short_url = generate_code()
    return save_url( short_url, long_url )
