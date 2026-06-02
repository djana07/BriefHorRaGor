from db.models import Base
from db.session import engine

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables créées avec succès")
    print(engine)


if __name__ == "__main__":
    create_tables()