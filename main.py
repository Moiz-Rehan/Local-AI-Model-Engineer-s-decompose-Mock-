from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(title="Story Submission API")

class StorySubmission(BaseModel):
    title: str
    content: str
    author: Optional[str] = None
    tags: Optional[list[str]] = None

# Mock NLP Parsing function
def mock_nlp_parse(story_content: str):
    """Stub for NLP parsing service until Module M2 is ready."""
    return {
        "status": "success",
        "parsed_entities": ["character1", "location1"],
        "sentiment": "positive",
        "summary": story_content[:200] + "..." if len(story_content) > 200 else story_content,
        "message": "This is mock data from NLP stub"
    }

@app.post("/submit-story")
async def submit_story(story: StorySubmission):
    """API endpoint to accept raw story submission"""
    try:
        # Stub connection to NLP parsing
        nlp_result = mock_nlp_parse(story.content)
        
        response = {
            "message": "Story submitted successfully",
            "story_id": "story_" + str(hash(story.title)),  # simple ID
            "nlp_parse": nlp_result,
            "received": {
                "title": story.title,
                "content_length": len(story.content),
                "author": story.author
            }
        }
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Story Submission API is running. Use /submit-story endpoint."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
