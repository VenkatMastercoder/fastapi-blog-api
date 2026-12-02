from fastapi import FastAPI, HTTPException

from dotenv import load_dotenv
import os

from datetime import datetime
from sqlalchemy import create_engine, Column, String, Text, DateTime, text
from sqlalchemy.orm import sessionmaker, declarative_base

from pydantic import BaseModel

import asyncio

import json
import asyncio


# ---------- Load .env ----------
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL").replace("postgresql://", "postgresql+psycopg://")

# ---------- Connect to the database ----------
engine = create_engine(DATABASE_URL, echo=True, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

# ---------- Model (table) ----------
Base = declarative_base()

class Blog(Base):
    __tablename__ = "blogs"

    id         = Column(String, primary_key=True)
    title      = Column(String, nullable=False)
    content    = Column(Text)
    author     = Column(String)
    category   = Column(String)
    image_url  = Column(String)
    created_at = Column(DateTime, default=datetime.now)

# ---------- Migrate: create tables in Neon ----------
def db_init():
    try:
        Base.metadata.create_all(engine)
        print("Tables ready")
    except Exception as e:
        print("Migration failed:", e)

db_init()

# ---------- Create the backend server ----------
app = FastAPI()

# ---------- Test routes ----------
@app.get("/")
def home():
  return "API Working - FastAPI"

@app.get("/db-test")
def response_function():
  db = SessionLocal()
  try:
    db.execute(text("SELECT 1"))
    return "DB Connected"
  except Exception as e:
    raise HTTPException(500, f"{e}")

# ---------- 6. Respone Shape (Pydantic) ----------
class BlogResponse(BaseModel):
  id: str
  title: str
  content: str
  author: str
  category: str
  image_url: str
  created_at: datetime

class BlogRequest(BaseModel):
  title: str
  content: str
  author: str
  category: str
  image_url: str


# ---------- GET - list all Blogs ----------
@app.get("/blogs", response_model=list[BlogResponse])
def get_blogs():
  # Data the Client [ No ]

  # DB Logic
  db = SessionLocal() # Open a Session to the Database
  try:
    blogs = db.query(Blog).all() # Query all Blogs from the Database
    # Send the Data to the Client [ JSON ]
    return blogs
  except Exception as e:
    raise HTTPException(500, f"{e}")
  finally:
    db.close() # Close the Session to the Database

# ---------- POST - Create a new Blog ----------
@app.post("/blogs")
def create_blog(blog: dict, response_model=BlogResponse):
    db = SessionLocal()
    try:
        print("--->Object :", blog)
        new_blog = Blog(**blog)  # dict → ORM object
        print("--->ORM Object:", new_blog)
        db.add(new_blog)
        db.commit()
        return new_blog
    except Exception as e:
        db.rollback()
        raise HTTPException(400, f"Could not create: {e}")
    finally:
        db.close()

# ---------- PUT - Update a new Blog ----------
@app.put("/blogs")
def update_blog(blog: dict):
    db = SessionLocal()
    try:
      count = db.query(Blog).filter(Blog.id == blog["id"]).update(blog)

      if count == 0:
        raise HTTPException(404, "Blog not found")
      db.commit()

      return "Blog Updated"
        
    except Exception as e:
        db.rollback()
        raise HTTPException(400, f"Could not create: {e}")
    finally:
        db.close()

# ---------- delete - Delete a Blog ----------
@app.delete("/blogs")
def delete_blog(blog: dict):
    db = SessionLocal()
    try:
      row = db.get(Blog, blog["id"])

      if row is None:
        raise HTTPException(404, "Blog not found")
      
      db.delete(row)
      db.commit()

      return "Blog Deleted"
        
    except Exception as e:
        db.rollback()
        raise HTTPException(400, f"Could not create: {e}")
    finally:
        db.close()


# ---------- 14. async def — wait without blocking ----------
# GET http://localhost:8000/slow
@app.get("/slow")
async def slow():
    await asyncio.sleep(5)  # other requests keep running
    return {"msg": "done after 2 seconds"}

# ---------- 15. JSON handling in Python ----------
# GET http://localhost:8000/json-demo
@app.get("/json-demo")
def json_demo():
    text_data = '{"title": "Hello", "likes": 5, "published": true, "tags": null}'

    blog = json.loads(text_data)  # JSON text → Python dict
    blog["likes"] += 1            # use it like a normal dict

    back_to_text = json.dumps(blog, indent=2)  # dict → JSON text

    return {
        "python_dict": blog,          # FastAPI sends this as JSON
        "json_string": back_to_text,  # plain string
        "types": {k: type(v).__name__ for k, v in blog.items()},
    }
