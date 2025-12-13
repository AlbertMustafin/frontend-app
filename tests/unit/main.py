// Timestamp: 2025-12-13 01:12:58

import re
def is_valid_email(email: str) -> bool:
    pattern = r'^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$'
    return bool(re.match(pattern, email))

