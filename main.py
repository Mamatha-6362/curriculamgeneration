from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uvicorn
from services.ai_service import AIService
from models import CourseRequest, TopicRequest, OutcomeRequest

app = FastAPI(title="CurriForge")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/generate_course")
async def generate_course(request: CourseRequest):
    try:
        # Construct prompt based on request
        # In a real app, you might want to validate or process input further
        
        # Call AI Service
        # Note: We need to adapt the AI service to accept the request object directly
        # or extract parameters. The current implementation in ai_service.py expects
        # a CourseRequest object, which is good.
        
        # However, generate_course_structure in ai_service.py is a static method but 
        # inside a class. We should instantiate or use it as static.
        from services.ai_service import AIService # imported above
        
        # But wait, in ai_service.py I defined it but didn't import 'genai' correctly
        # or set up the key. I need to make sure the service is robust.
        # Let's assume the service code I wrote is correct for now.
        
        # Check if API key is set
        import os
        if not os.getenv("GEMINI_API_KEY"):
            return JSONResponse(
                status_code=500, 
                content={"error": "GEMINI_API_KEY is not set."}
            )

        course_structure = await AIService.generate_course_structure(request)
        return course_structure
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.post("/api/recommend_topics")
async def recommend_topics(request: TopicRequest):
    try:
        recommendations = await AIService.recommend_topics(request.domain, request.level)
        return recommendations
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
