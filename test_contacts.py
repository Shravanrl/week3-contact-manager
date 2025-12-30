
from contacts_manager import validate_phone, validate_email

assert validate_phone("1234567890")[0]
assert validate_email("test@example.com")

print("All tests passed!")
