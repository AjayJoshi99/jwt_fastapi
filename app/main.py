from fastapi import FastAPI, Depends
from pyrate_limiter import Duration, Limiter, Rate
from fastapi_limiter.depends import RateLimiter

from app.api.auth import auth_router
from app.api.task import task_router
from app.api.admin import admin_router
from app.api.user import user_router
from app.db.base import Base
from app.db.session import engine
from app.exceptions.exceptions import (UserAlreadyExists,  PasswordMismatch, 
                                       UserDoesNotExist, NoTaskForUser, 
                                       UnauthenticatedAccess, InvalidToken,
                                       TokenExpired, AccountLockException)
from app.exceptions.handlers import (task_not_exixts_for_user, user_exixts_exception , 
                                     password_missmatched, user_does_not_exists, 
                                     admin_only_resource, invalid_token,
                                     token_expired, account_lock_handler)


Base.metadata.create_all(bind=engine)

global_rate_limit = RateLimiter(limiter=Limiter(Rate(60, Duration.SECOND * 5)))

app = FastAPI(
    dependencies=[Depends(global_rate_limit)]
)

app.add_exception_handler(UserAlreadyExists, user_exixts_exception)
app.add_exception_handler(PasswordMismatch, password_missmatched)
app.add_exception_handler(UserDoesNotExist, user_does_not_exists)
app.add_exception_handler(NoTaskForUser, task_not_exixts_for_user)
app.add_exception_handler(UnauthenticatedAccess, admin_only_resource)
app.add_exception_handler(InvalidToken, invalid_token)
app.add_exception_handler(TokenExpired, token_expired)
app.add_exception_handler(AccountLockException, account_lock_handler)

app.include_router(router=admin_router, prefix='/admin', tags=['Admin Endpoints'])
app.include_router(router=auth_router, prefix="/auth", tags=['Auth Endpoints'])
app.include_router(router=user_router, tags=['User Endpoints'])
app.include_router(router=task_router, tags=['Tasks Endpoints'])
