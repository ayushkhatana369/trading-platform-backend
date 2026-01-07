from enum import Enum
class UserRole(str, Enum):
    admin = "admin"
    trader = "trader"
    viewer = "viewer"