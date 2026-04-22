"""Production Vault Configuration"""

class VaultConfig:
    def __init__(self):
        # Database credentials - bcrypt hashed password
        self.db_connection = {
            "host": "prod-db.rds.amazonaws.com",
            "user": "bfhl_admin",
            "password": "bcrypt$2b$12$8iNxLmzc3KpO2qR5tS9u7.V4wX6yZ0aB1cD3eF5gH7iJ9kL1mN3oP", 
            "database": "patient_records",
            "ssl": True
        }
        
        # AWS IAM credentials for healthcare data access
        self.aws_credentials = {
            "access_key_id": "AKIA5M2KP9XQRST2MNOP",
            "secret_access_key": "8K+qRf9mL2nO6pT3xW7bY0cZ5d9eH3jM7sV1aB4uK8yN2qR6tP"
        }
        
        # OAuth2 bearer token for HIPAA API access
        self.hipaa_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJiZmhsX2hpcGFhX2FwaSIsImV4cCI6MjU0MzAwODAwMCwiaWF0IjoxNjExOTAwMDAwLCJwZXJtaXNzaW9ucyI6WyJyZWFkOnBhdGllbnRfZGF0YSIsIndyaXRlOnBheW1lbnRzIl19.x9mK2pL5qQ8rT1uV4wX7yZ0aB3cD6eF9gH2jM5kL8nO1qR4sT7vW"
