class UserAlreadyExists(Exception):
    def __init__(self, detail, name):
        self.detail = detail 
        self.name = name


class PasswordMismatch(Exception):
    def __init__(self, detail):
        self.detail = detail 


class UserDoesNotExist(Exception):
    def __init__(self, detail, name):
        self.detail = detail 
        self.name = name


class NoTaskForUser(Exception):
    def __init__(self, detail, task_id, user_id):
        self.detail = detail 
        self.task_id = task_id
        self.user_id = user_id


class UnauthenticatedAccess(Exception):
    def __init__(self, detail, user_id):
        self.detail = detail 
        self.user_id = user_id


class InvalidToken(Exception):
    def __init__(self, detail):
        self.detail = detail 


class TokenExpired(Exception):
    def __init__(self, detail):
        self.detail = detail 


class AccountLockException(Exception):
    def __init__(self, detail):
        self.detail = detail 
        