"""
Demo Account Seeding Tests

The demo logins are published in the README, so the accounts may exist only
where SEED_DEMO_ACCOUNTS is switched on.
"""
import pytest
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import async_sessionmaker

from app import database, main, seed
from app.auth.jwt_handler import verify_password
from app.config import Settings
from app.models import User, UserRole
from app.models.encyclopedia import CropInfo
from app.models.market import MarketPrice
from app.models.question import Question


@pytest.fixture
def start_up(test_db, monkeypatch):
    """Run the start-up seeding on the test database with the given environment."""
    async def run(**env):
        for name in ("SEED_DEMO_ACCOUNTS", "DEMO_ADMIN_PASSWORD"):
            monkeypatch.delenv(name, raising=False)
        for name, value in env.items():
            monkeypatch.setenv(name, value)
        settings = Settings(_env_file=None)  # ignore the developer's own .env
        monkeypatch.setattr(seed, "get_settings", lambda: settings)
        monkeypatch.setattr(
            database, "async_session_maker", async_sessionmaker(test_db.bind)
        )
        await database.init_data()

    return run


async def count(db, model) -> int:
    return await db.scalar(select(func.count()).select_from(model))


@pytest.mark.asyncio
@pytest.mark.parametrize("env", [
    {},
    {"SEED_DEMO_ACCOUNTS": "false", "DEMO_ADMIN_PASSWORD": "local-admin-password"},
])
async def test_no_accounts_unless_switched_on(start_up, test_db, env):
    await start_up(**env)

    assert await count(test_db, User) == 0
    assert await count(test_db, Question) == 0
    # The reference data does not depend on the setting.
    assert await count(test_db, MarketPrice) > 0
    assert await count(test_db, CropInfo) > 0


@pytest.mark.asyncio
async def test_accounts_created_when_switched_on(start_up, test_db):
    await start_up(SEED_DEMO_ACCOUNTS="true", DEMO_ADMIN_PASSWORD="local-admin-password")

    users = {user.email: user for user in await test_db.scalars(select(User))}
    assert set(users) == {
        "admin@cropdiagnosis.com",
        "farmer1@example.com",
        "farmer2@example.com",
        "expert1@example.com",
        "expert2@example.com",
    }
    assert await count(test_db, Question) > 0

    admin = users["admin@cropdiagnosis.com"]
    assert admin.role == UserRole.ADMIN
    assert verify_password("local-admin-password", admin.password_hash)
    assert not verify_password("admin123", admin.password_hash)


@pytest.mark.asyncio
async def test_start_up_refuses_accounts_without_admin_password(monkeypatch):
    settings = Settings(
        _env_file=None,
        jwt_secret_key="test-secret",
        seed_demo_accounts=True,
        demo_admin_password="",
    )
    monkeypatch.setattr(main, "settings", settings)

    with pytest.raises(RuntimeError, match="DEMO_ADMIN_PASSWORD"):
        async with main.lifespan(main.app):
            pass
