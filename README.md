# Story Submission API

## Objective
Built story-submission intake and stubbed the parsing connection.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the API:
   ```bash
   python main.py
   ```

3. Test the endpoint:
   - POST to http://localhost:8000/submit-story
   - Body (JSON):
     ```json
     {
       "title": "My First Story",
       "content": "Once upon a time...",
       "author": "User123"
     }
     ```

## Subtasks Completed
- API endpoint for raw story submission
- Mock NLP parsing stub
- Basic documentation

Ready for Module M2 integration.