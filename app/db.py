import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.models import Base, Project, Task

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]
engine = create_engine(DATABASE_URL, echo=True)

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    
    with Session(engine) as session:
        project = Project(name="Launch")
        project.tasks = [
            Task(title="Write release notes", priority="high"),
            Task(title="Tag the build", priority="medium"),
        ]
        session.add(project)
        session.commit()