from __future__ import annotations
from datetime import datetime, timezone
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):    
    pass

class Project(Base):
    __tablename__ = "projects"
    
    id: Mapped[int] = mapped_column(primary_key=True)    
    # TODO: make `name` UNIQUE so two projects can't share a name.    
    name: Mapped[str] = mapped_column(String(100), unique=True)    
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))    
    # TODO: add a one-to-many relationship to Task (back_populates="project").
    tasks: Mapped[list["Task"]] = relationship(back_populates="project")
    
class Task(Base):
    __tablename__ = "tasks"    
    # TODO: add __table_args__ with a CHECK constraint limiting priority    
    #       to ('low','medium','high').    
    
    id: Mapped[int] = mapped_column(primary_key=True)    
    title: Mapped[str] = mapped_column(String(200))    
    priority: Mapped[str] = mapped_column(String(10), default="medium")    
    done: Mapped[bool] = mapped_column(default=False)    
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))
    project: Mapped["Project"] = relationship("Project", back_populates="tasks")
    
    # TODO: add a `due_date` column (nullable datetime).     
    # TODO: add the matching relationship back to Project (back_populates="tasks").