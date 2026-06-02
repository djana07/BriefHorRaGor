from db.session import engine
from db.models import Base

def test_db():
    Base.metadata.create_all(bind=engine)
    print("✅ DB OK")

if __name__ == "__main__":
    test_db()