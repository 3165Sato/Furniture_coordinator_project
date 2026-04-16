from __future__ import annotations

import uuid
from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import ARRAY, JSONB, UUID, VARCHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """全モデルの基底クラス。"""


class Product(Base):
    """商品マスタを表すモデル。"""

    __tablename__ = "products"
    __table_args__ = (
        UniqueConstraint("source", "external_id", name="uq_products_source_external_id"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    source: Mapped[str] = mapped_column(VARCHAR(20), nullable=False)
    external_id: Mapped[str] = mapped_column(VARCHAR(255), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    category: Mapped[str] = mapped_column(VARCHAR(50), nullable=False)
    style_tags: Mapped[list[str]] = mapped_column(ARRAY(Text), default=list, nullable=False)
    image_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    product_url: Mapped[str] = mapped_column(Text, nullable=False)
    in_stock: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1536), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            "Product("
            f"id={self.id!s}, "
            f"source={self.source!r}, "
            f"external_id={self.external_id!r}, "
            f"category={self.category!r}, "
            f"price={self.price!r}"
            ")"
        )


class CoordinateRequest(Base):
    """ユーザーのコーディネート依頼履歴を表すモデル。"""

    __tablename__ = "coordinate_requests"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    user_input: Mapped[str] = mapped_column(Text, nullable=False)
    parsed_conditions: Mapped[dict[str, object]] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    results: Mapped[list[CoordinateResult]] = relationship(
        back_populates="request",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            "CoordinateRequest("
            f"id={self.id!s}, "
            f"user_input={self.user_input[:30]!r}"
            ")"
        )


class CoordinateResult(Base):
    """コーディネート生成結果を表すモデル。"""

    __tablename__ = "coordinate_results"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    request_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("coordinate_requests.id", ondelete="CASCADE"),
        nullable=False,
    )
    selected_product_ids: Mapped[list[uuid.UUID]] = mapped_column(
        ARRAY(UUID(as_uuid=True)),
        nullable=False,
    )
    overall_reason: Mapped[str] = mapped_column(Text, nullable=False)
    item_reasons: Mapped[dict[str, str]] = mapped_column(JSONB, nullable=False)
    total_price: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    request: Mapped[CoordinateRequest] = relationship(back_populates="results")

    def __repr__(self) -> str:
        return (
            "CoordinateResult("
            f"id={self.id!s}, "
            f"request_id={self.request_id!s}, "
            f"total_price={self.total_price!r}"
            ")"
        )
