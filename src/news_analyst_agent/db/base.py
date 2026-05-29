# src/news_analyst_agent/db/base.py

from datetime import datetime
from typing import Annotated
import uuid

from sqlalchemy import MetaData, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import DeclarativeBase, mapped_column


# ─────────────────────────────────────────────────────────────
# 1. 네이밍 컨벤션 — Alembic autogenerate가 안정적으로 동작하게
# ─────────────────────────────────────────────────────────────
NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_N_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


# ─────────────────────────────────────────────────────────────
# 2. Base 클래스 — 모든 ORM 모델이 상속할 뿌리
# ─────────────────────────────────────────────────────────────
class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)


# ─────────────────────────────────────────────────────────────
# 3. 공통 컬럼 alias — 모델 코드를 간결하게
# ─────────────────────────────────────────────────────────────
uuid_pk = Annotated[
    uuid.UUID,
    mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4),
]
int_pk = Annotated[
    int,
    mapped_column(primary_key=True, autoincrement=True),
]
created_at_col = Annotated[
    datetime,
    mapped_column(nullable=False, server_default=func.now()),
]
jsonb_col = Annotated[
    dict,
    mapped_column(JSONB),
]
