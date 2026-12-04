"""Create realistic pending-approval demo records without pretending any AI work ran."""
from sqlalchemy import select
from app.db import Base, engine, SessionLocal
from app.models import User, Project, Task
from app.config import settings

def main():
    if not settings.admin_email:
        raise SystemExit("Set ADMIN_EMAIL before seeding.")
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        admin = db.scalar(select(User).where(User.email == settings.admin_email.lower()))
        if not admin:
            raise SystemExit("Admin user not found. Start the app once to provision it.")
        project = db.scalar(select(Project).where(Project.owner_id == admin.id, Project.name == "Demo Client Portal"))
        if not project:
            project = Project(owner_id=admin.id, name="Demo Client Portal",
                brief="A small business needs a secure client portal to track service requests, project milestones, invoices, and support messages. The portal should be responsive, accessible, and use PostgreSQL.")
            db.add(project)
            db.flush()
        samples = [
            ("software_architect", "Design the system architecture, core modules, API contracts, and security boundaries for this client portal."),
            ("frontend_developer", "Propose a responsive dashboard layout and provide a component-level implementation plan for the client portal."),
            ("qa_engineer", "Create a practical test plan with functional, accessibility, authorization, and edge-case tests for this portal."),
        ]
        for agent, instruction in samples:
            existing = db.scalar(select(Task).where(Task.project_id == project.id, Task.agent == agent, Task.instruction == instruction))
            if not existing:
                db.add(Task(project_id=project.id, agent=agent, instruction=instruction, status="pending_approval"))
        db.commit()
        print(f"Demo data ready: project #{project.id}; 3 tasks awaiting admin approval. No AI calls were made.")
if __name__ == "__main__":
    main()
