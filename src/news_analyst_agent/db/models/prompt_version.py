from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from news_analyst_agent.db.base import Base, created_at_col, int_pk


class PromptVersion(Base):
    __tablename__ = "prompt_version"

    id: Mapped[int_pk]
    version: Mapped[str] = mapped_column(String(32), nullable=False, unique=True)
    prompt_body: Mapped[str] = mapped_column(Text, nullable=False)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("prompt_version.id", ondelete="RESTRICT"),
        nullable=True,
    )
    change_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(16), nullable=False)
    created_at: Mapped[created_at_col]

    parent: Mapped["PromptVersion | None"] = relationship(
        "PromptVersion",
        remote_side="PromptVersion.id",
        back_populates="children",
    )
    children: Mapped[list["PromptVersion"]] = relationship(
        "PromptVersion",
        back_populates="parent",
    )

    __table_args__ = (CheckConstraint("status IN ('active', 'retired')", name="status_valid"),)
