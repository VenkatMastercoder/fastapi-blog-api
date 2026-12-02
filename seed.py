from main import Blog, SessionLocal

blogs = [
    {
        "id": "1",
        "title": "Getting Started with Python",
        "content": "Python is a beginner-friendly programming language used in web development, automation and AI.",
        "author": "Ravi",
        "category": "Programming",
        "image_url": "https://picsum.photos/seed/python/800/450",
    },
    {
        "id": "2",
        "title": "Introduction to FastAPI",
        "content": "FastAPI is a Python framework for building fast and easy-to-use REST APIs.",
        "author": "Arun",
        "category": "Backend",
        "image_url": "https://picsum.photos/seed/fastapi/800/450",
    },
    {
        "id": "3",
        "title": "Understanding REST APIs",
        "content": "REST APIs allow frontend and backend applications to communicate over HTTP.",
        "author": "Karthik",
        "category": "Backend",
        "image_url": "https://picsum.photos/seed/restapi/800/450",
    },
    {
        "id": "4",
        "title": "SQL for Beginners",
        "content": "Learn how to create tables, insert records and retrieve data using SQL.",
        "author": "Sneha",
        "category": "Database",
        "image_url": "https://picsum.photos/seed/sql/800/450",
    },
    {
        "id": "5",
        "title": "What is Artificial Intelligence?",
        "content": "Artificial intelligence helps computers perform tasks such as recognizing patterns and generating text.",
        "author": "Divya",
        "category": "AI",
        "image_url": "https://picsum.photos/seed/ai/800/450",
    },
    {
        "id": "6",
        "title": "Introduction to Machine Learning",
        "content": "Machine learning enables computers to learn patterns from data and make predictions.",
        "author": "Rahul",
        "category": "AI",
        "image_url": "https://picsum.photos/seed/ml/800/450",
    },
    {
        "id": "7",
        "title": "Learning JavaScript",
        "content": "JavaScript brings interactivity to websites and can also be used on the backend.",
        "author": "Ravi",
        "category": "Programming",
        "image_url": "https://picsum.photos/seed/javascript/800/450",
    },
    {
        "id": "8",
        "title": "React for Beginners",
        "content": "React helps developers build reusable components and interactive user interfaces.",
        "author": "Meena",
        "category": "Frontend",
        "image_url": "https://picsum.photos/seed/react/800/450",
    },
    {
        "id": "9",
        "title": "Understanding HTML and CSS",
        "content": "HTML provides the structure of a webpage while CSS controls its appearance.",
        "author": "Arun",
        "category": "Frontend",
        "image_url": "https://picsum.photos/seed/htmlcss/800/450",
    },
    {
        "id": "10",
        "title": "Getting Started with PostgreSQL",
        "content": "PostgreSQL is an open-source relational database used to store structured data.",
        "author": "Karthik",
        "category": "Database",
        "image_url": "https://picsum.photos/seed/postgres/800/450",
    },
    {
        "id": "11",
        "title": "Introduction to Docker",
        "content": "Docker packages applications and their dependencies into portable containers.",
        "author": "Vijay",
        "category": "DevOps",
        "image_url": "https://picsum.photos/seed/docker/800/450",
    },
    {
        "id": "12",
        "title": "Understanding Kubernetes",
        "content": "Kubernetes helps deploy, manage and scale containerized applications.",
        "author": "Vijay",
        "category": "DevOps",
        "image_url": "https://picsum.photos/seed/kubernetes/800/450",
    },
    {
        "id": "13",
        "title": "Git and GitHub Basics",
        "content": "Git tracks changes in code and GitHub helps developers collaborate on projects.",
        "author": "Sneha",
        "category": "Developer Tools",
        "image_url": "https://picsum.photos/seed/git/800/450",
    },
    {
        "id": "14",
        "title": "Introduction to Cloud Computing",
        "content": "Cloud computing provides computing resources over the internet on demand.",
        "author": "Rahul",
        "category": "Cloud",
        "image_url": "https://picsum.photos/seed/cloud/800/450",
    },
    {
        "id": "15",
        "title": "Understanding Large Language Models",
        "content": "Large language models learn patterns in text and generate responses based on context.",
        "author": "Divya",
        "category": "AI",
        "image_url": "https://picsum.photos/seed/llm/800/450",
    },
    {
        "id": "16",
        "title": "Prompt Engineering Basics",
        "content": "Clear instructions and useful context help AI models produce more relevant responses.",
        "author": "Meena",
        "category": "AI",
        "image_url": "https://picsum.photos/seed/prompt/800/450",
    },
    {
        "id": "17",
        "title": "Working with SQLAlchemy ORM",
        "content": "SQLAlchemy ORM allows developers to interact with database tables using Python objects.",
        "author": "Ravi",
        "category": "Database",
        "image_url": "https://picsum.photos/seed/orm/800/450",
    },
    {
        "id": "18",
        "title": "Building Your First CRUD API",
        "content": "Learn to create, read, update and delete database records through API endpoints.",
        "author": "Arun",
        "category": "Backend",
        "image_url": "https://picsum.photos/seed/crud/800/450",
    },
    {
        "id": "19",
        "title": "Introduction to Cybersecurity",
        "content": "Cybersecurity protects applications, networks and information from unauthorized access.",
        "author": "Karthik",
        "category": "Security",
        "image_url": "https://picsum.photos/seed/security/800/450",
    },
    {
        "id": "20",
        "title": "Roadmap to Full Stack Development",
        "content": "Full stack development involves frontend, backend, databases and application deployment.",
        "author": "Sneha",
        "category": "Career",
        "image_url": "https://picsum.photos/seed/fullstack/800/450",
    },
]

def seed():
    db = SessionLocal()
    try:
        for blog in blogs:
            if db.get(Blog, blog["id"]) is None:
                db.add(Blog(**blog))
        db.commit()
        print("Blog seeding completed successfully!")
    except Exception as e:
        db.rollback()
        print("Seeding failed:", e)
    finally:
        db.close()


if __name__ == "__main__":
    seed()
