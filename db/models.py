from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class HorrorMovie(Base):
    __tablename__ = "horror_movies"

    id = Column(Integer, primary_key=True)

    title = Column(String, nullable=False)
    release_date = Column(String)

    tmdb_id = Column(Integer, unique=True)

    imdb_rating = Column(Float)
    rt_score = Column(Integer)

    overview = Column(String)