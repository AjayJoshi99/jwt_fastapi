class UserAlreadyExists(Exception):
    def __init__(self, detail):
        self.detail = detail 


class PasswordMismatch(Exception):
    def __init__(self, detail):
        self.detail = detail 

class UserDoesNotExist(Exception):
    def __init__(self, detail):
        self.detail = detail 