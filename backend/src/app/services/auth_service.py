import os
from datetime import UTC, datetime, timedelta
from uuid import UUID

from jose import jwt
from pwdlib import PasswordHash

from app.models.user import User
from app.repositories.user_repository import DuplicateEmailError, UserRepository


class InvalidCredentialsError(Exception):
    """Raised when the supplied login credentials are invalid."""


class AuthService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users
        self.password_hash = PasswordHash.recommended()

    async def register(self, *, name: str, email: str, password: str) -> User:
        if await self.users.get_by_email(email) is not None:
            raise DuplicateEmailError

        return await self.users.create(
            name=name,
            email=email,
            password_hash=self.password_hash.hash(password),
        )

    async def login(self, *, email: str, password: str) -> str:
        user = await self.users.get_by_email(email)
        if (
            user is None
            or not user.is_active
            or not self.password_hash.verify(password, user.password_hash)
        ):
            raise InvalidCredentialsError

        return self._create_access_token(user.id)

    @staticmethod
    def _create_access_token(subject: UUID) -> str:
        secret_key = os.environ.get("JWT_SECRET_KEY")
        if not secret_key:
            raise RuntimeError("JWT_SECRET_KEY is not set")

        algorithm = os.environ.get("JWT_ALGORITHM", "HS256")
        try:
            expires_minutes = int(os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
        except ValueError as exc:
            raise RuntimeError("ACCESS_TOKEN_EXPIRE_MINUTES must be an integer") from exc
        if expires_minutes <= 0:
            raise RuntimeError("ACCESS_TOKEN_EXPIRE_MINUTES must be positive")

        now = datetime.now(UTC)
        return jwt.encode(
            {
                "sub": str(subject),
                "iat": now,
                "exp": now + timedelta(minutes=expires_minutes),
            },
            secret_key,
            algorithm=algorithm,
        )
