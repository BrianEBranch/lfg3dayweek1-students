from sqlalchemy.orm import Session
from app.db import engine
from app.models import Project, Task

with Session(engine) as session:
    project = Project(name="Launch")
    project.tasks = [
        Task(title="Write release notes", priority="high"),
        Task(title="Tag the build", priority="medium"),
    ]
    session.add(project)
    session.commit()