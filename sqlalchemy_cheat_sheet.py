"""
SQLAlchemy 2.0 (Python SQL Toolkit & ORM) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Engine Creation, Declarative Models (SQLAlchemy 2.0
`Mapped` / `mapped_column`), Relationships (1-to-Many & Many-to-Many), Session &
CRUD (Create/Read/Update/Delete), Querying (`select`, `where`, `order_by`, `limit`,
`join`, Aggregations), Raw SQL (`text()`), Bulk Operations, Transactions &
Error Handling, and Pandas Integration.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require the `sqlalchemy` package or a running database are
commented out so the file passes syntax checks cleanly and stays safe to keep
alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & ENGINE SETUP
# =============================================================================
# Install: pip install -U sqlalchemy
# Optional drivers:
#   PostgreSQL: pip install psycopg[binary]
#   MySQL:      pip install pymysql
# from sqlalchemy import create_engine
# import sqlalchemy
# print("SQLAlchemy version:", sqlalchemy.__version__)

# SQLite (file-based or in-memory — zero setup)
# engine = create_engine("sqlite:///maintenance.db", echo=False)
# engine_mem = create_engine("sqlite:///:memory:", echo=True)  # echo=True logs SQL

# PostgreSQL / MySQL connection URL formats
# pg_engine = create_engine("postgresql+psycopg://user:password@localhost:5432/mydb")
# mysql_engine = create_engine("mysql+pymysql://user:password@localhost:3306/mydb")


# =============================================================================
# 2. DECLARATIVE MODELS (SQLAlchemy 2.0 Typed ORM Style)
# =============================================================================
# from datetime import datetime
# from typing import Optional, List
# from sqlalchemy import String, Float, ForeignKey, DateTime, func
# from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# class Base(DeclarativeBase):
#     pass

# class Asset(Base):
#     __tablename__ = "assets"
#
#     id: Mapped[int] = mapped_column(primary_key=True)
#     tag: Mapped[str] = mapped_column(String(32), unique=True, index=True)
#     name: Mapped[str] = mapped_column(String(120))
#     location: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
#     created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
#
#     # One-to-Many relationship (Asset -> SensorReadings)
#     readings: Mapped[List["SensorReading"]] = relationship(
#         back_populates="asset", cascade="all, delete-orphan"
#     )
#
#     def __repr__(self) -> str:
#         return f"<Asset(id={self.id}, tag={self.tag!r})>"

# class SensorReading(Base):
#     __tablename__ = "sensor_readings"
#
#     id: Mapped[int] = mapped_column(primary_key=True)
#     asset_id: Mapped[int] = mapped_column(ForeignKey("assets.id", ondelete="CASCADE"))
#     temperature_c: Mapped[float] = mapped_column(Float)
#     vibration_mm_s: Mapped[float] = mapped_column(Float)
#     recorded_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
#
#     asset: Mapped["Asset"] = relationship(back_populates="readings")

# Create all tables defined on Base (safe to run repeatedly — skips existing)
# Base.metadata.create_all(engine)


# =============================================================================
# 3. CREATE (Inserting Single & Multiple Rows via Session)
# =============================================================================
# from sqlalchemy.orm import Session

# with Session(engine) as session:
#     pump = Asset(tag="P-101", name="Boiler Feed Pump", location="Unit 1")
#     pump.readings.append(SensorReading(temperature_c=72.4, vibration_mm_s=2.8))
#     session.add(pump)
#     session.commit()                 # Flushes & commits transaction to DB
#     session.refresh(pump)            # Reloads auto-generated fields (e.g., id)
#     print("Inserted Asset ID:", pump.id)

# Insert multiple rows at once
# with Session(engine) as session:
#     assets = [
#         Asset(tag="P-102", name="Cooling Water Pump", location="Unit 1"),
#         Asset(tag="M-201", name="Induced Draft Fan Motor", location="Unit 2"),
#     ]
#     session.add_all(assets)
#     session.commit()


# =============================================================================
# 4. READ & QUERYING (`select`, `where`, `order_by`, `limit`)
# =============================================================================
# from sqlalchemy import select, and_, or_
# from sqlalchemy.orm import Session

# with Session(engine) as session:
#     # Fetch single row by primary key
#     asset = session.get(Asset, 1)
#
#     # Fetch first match (or None)
#     stmt = select(Asset).where(Asset.tag == "P-101")
#     pump = session.scalars(stmt).first()
#
#     # Fetch all rows with compound filters, sorting & limit
#     stmt = (
#         select(SensorReading)
#         .where(
#             and_(
#                 SensorReading.temperature_c > 70.0,
#                 SensorReading.vibration_mm_s >= 2.5,
#             )
#         )
#         .order_by(SensorReading.temperature_c.desc())
#         .limit(10)
#     )
#     readings = session.scalars(stmt).all()
#
#     # OR condition + LIKE pattern match
#     stmt_or = select(Asset).where(
#         or_(Asset.tag.like("P-%"), Asset.location == "Unit 2")
#     )
#     matched = session.scalars(stmt_or).all()


# =============================================================================
# 5. JOINS, GROUP BY & AGGREGATIONS
# =============================================================================
# from sqlalchemy import select, func
# from sqlalchemy.orm import Session

# with Session(engine) as session:
#     stmt = (
#         select(
#             Asset.tag,
#             func.count(SensorReading.id).label("reading_count"),
#             func.avg(SensorReading.temperature_c).label("avg_temp"),
#             func.max(SensorReading.vibration_mm_s).label("max_vib"),
#         )
#         .join(SensorReading, Asset.id == SensorReading.asset_id)
#         .group_by(Asset.tag)
#         .order_by(func.avg(SensorReading.temperature_c).desc())
#     )
#     for row in session.execute(stmt).all():
#         print(row.tag, row.reading_count, round(row.avg_temp, 2), row.max_vib)


# =============================================================================
# 6. UPDATE & DELETE
# =============================================================================
# from sqlalchemy import update, delete
# from sqlalchemy.orm import Session

# --- A. ORM object update ---
# with Session(engine) as session:
#     asset = session.get(Asset, 1)
#     if asset:
#         asset.location = "Unit 1 - Bay B"
#         session.commit()

# --- B. Bulk SQL UPDATE (does not load objects into memory) ---
# with Session(engine) as session:
#     stmt = (
#         update(SensorReading)
#         .where(SensorReading.temperature_c > 120.0)
#         .values(temperature_c=120.0)
#     )
#     result = session.execute(stmt)
#     session.commit()
#     print("Rows updated:", result.rowcount)

# --- C. Bulk SQL DELETE ---
# with Session(engine) as session:
#     stmt = delete(SensorReading).where(SensorReading.temperature_c < 0.0)
#     result = session.execute(stmt)
#     session.commit()
#     print("Rows deleted:", result.rowcount)


# =============================================================================
# 7. RAW SQL WITH SAFE PARAMETER BINDING (`text()`)
# =============================================================================
# from sqlalchemy import text

# Always bind parameters (:name) — NEVER f-string user input into SQL!
# with engine.connect() as conn:
#     result = conn.execute(
#         text("SELECT id, tag, name FROM assets WHERE location = :loc"),
#         {"loc": "Unit 1"},
#     )
#     rows = result.mappings().all()   # Returns list of dict-like RowMapping objects
#     for r in rows:
#         print(r["tag"], r["name"])


# =============================================================================
# 8. TRANSACTIONS & ERROR HANDLING (`rollback`)
# =============================================================================
# from sqlalchemy.orm import Session
# from sqlalchemy.exc import IntegrityError, SQLAlchemyError

# with Session(engine) as session:
#     try:
#         dup = Asset(tag="P-101", name="Duplicate Tag")
#         session.add(dup)
#         session.commit()
#     except IntegrityError as e:
#         session.rollback()           # Always rollback failed transactions
#         print("Constraint violation (e.g., duplicate unique tag):", e.orig)
#     except SQLAlchemyError as e:
#         session.rollback()
#         print("Database error:", e)


# =============================================================================
# 9. PANDAS INTEGRATION (`read_sql` & `to_sql`)
# =============================================================================
# import pandas as pd
# from sqlalchemy import select

# Read query directly into a pandas DataFrame
# df = pd.read_sql(select(SensorReading), con=engine)

# Write a pandas DataFrame to a SQL table
# df.to_sql("sensor_readings_backup", con=engine, if_exists="replace", index=False)


if __name__ == "__main__":
    print("SQLAlchemy cheat sheet loaded cleanly (syntax OK)!")
