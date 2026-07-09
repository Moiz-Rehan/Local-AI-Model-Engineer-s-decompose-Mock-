from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict
import uvicorn
import sqlite3
import json
from datetime import datetime

app = FastAPI(title="Story Orchestration API")

# Initialize Database
def init_db():
    conn = sqlite3.connect("orchestration.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS stories (
            id TEXT PRIMARY KEY,
            title TEXT,
            content TEXT,
            author TEXT,
            status TEXT DEFAULT 'submitted',
            created_at TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS decompositions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            story_id TEXT,
            tasks TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

init_db()

class StorySubmission(BaseModel):
    title: str
    content: str
    author: Optional[str] = None
    tags: Optional[List[str]] = None

# Mock Decompose (Module M1 Stub)
def mock_decompose(story_content: str) -> List[Dict]:
    return [
        {"task_id": 1, "title": "Understand story requirements", "priority": "high", "estimated_hours": 3},
        {"task_id": 2, "title": "Break down into characters & plot", "priority": "medium", "estimated_hours": 5},
        {"task_id": 3, "title": "Write main content", "priority": "high", "estimated_hours": 8},
        {"task_id": 4, "title": "Review and refine", "priority": "medium", "estimated_hours": 4}
    ]

@app.post("/submit-story")
async def submit_story(story: StorySubmission):
    story_id = f"story_{int(datetime.now().timestamp())}"
    
    # Save to DB
    conn = sqlite3.connect("orchestration.db")
    conn.execute("INSERT INTO stories (id, title, content, author, created_at) VALUES (?, ?, ?, ?, ?)",
                 (story_id, story.title, story.content, story.author, datetime.now().isoformat()))
    
    tasks = mock_decompose(story.content)
    
    conn.execute("INSERT INTO decompositions (story_id, tasks, created_at) VALUES (?, ?, ?)",
                 (story_id, json.dumps(tasks), datetime.now().isoformat()))
    conn.commit()
    conn.close()
    
    return {
        "message": "Story submitted and decomposed successfully",
        "story_id": story_id,
        "tasks_count": len(tasks),
        "decomposition": tasks
    }

@app.get("/decomposition/{story_id}")
async def get_decomposition(story_id: str):
    conn = sqlite3.connect("orchestration.db")
    result = conn.execute("SELECT tasks FROM decompositions WHERE story_id = ?", (story_id,)).fetchone()
    conn.close()
    
    if not result:
        raise HTTPException(status_code=404, detail="No decomposition found")
    
    return {"story_id": story_id, "tasks": json.loads(result[0])}

@app.get("/")
async def root():
    return {"message": "✅ Story Orchestration API is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)