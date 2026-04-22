"""API Module"""

class API:
    def __init__(self):
        self.endpoints = []
    
    def register_endpoint(self, path, handler):
        self.endpoints.append((path, handler))
