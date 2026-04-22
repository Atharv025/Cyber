"""Security Module"""

class SecurityManager:
    def __init__(self):
        self.api_key = None
    
    def validate_token(self, token):
        return token is not None
