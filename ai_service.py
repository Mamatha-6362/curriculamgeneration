import os
import google.generativeai as genai
from models import CourseRequest, CourseStructure, TopicRecommendation, LearningOutcomes
from dotenv import load_dotenv
import json
import re

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Using the guaranteed available model from your list
model = genai.GenerativeModel('gemini-flash-latest')

class AIService:
    @staticmethod
    def _clean_json_response(text: str) -> str:
        """Helper to clean markdown code blocks from response."""
        # Remove ```json ... ``` or just ``` ... ```
        cleaned = re.sub(r'^```(?:json)?\s*', '', text, flags=re.MULTILINE)
        cleaned = re.sub(r'\s*```$', '', cleaned, flags=re.MULTILINE)
        return cleaned.strip()

    @staticmethod
    async def generate_course_structure(request: CourseRequest) -> CourseStructure:
        prompt = f"""
        Act as an expert curriculum designer. Create a structured course for the following request:
        Topic: {request.topic}
        Level: {request.level}
        Duration: {request.duration}
        Context: {request.additional_context or "None"}

        Output must be a valid JSON object matching this schema:
        {{
            "title": "Course Title",
            "description": "Course Description",
            "modules": [
                {{
                    "title": "Module Title",
                    "topics": [
                        {{
                            "title": "Topic Title",
                            "description": "Brief description of the topic",
                            "duration": "Duration for this topic"
                        }}
                    ]
                }}
            ],
            "learning_outcomes": ["Outcome 1", "Outcome 2"]
        }}
        """
        try:
            response = model.generate_content(prompt)
            json_str = AIService._clean_json_response(response.text)
            data = json.loads(json_str)
            return CourseStructure(**data)
        except Exception as e:
            print(f"Error generating course: {e}")
            # Return a dummy structure or re-raise
            raise ValueError(f"Failed to generate course: {e}")

    @staticmethod
    async def recommend_topics(domain: str, level: str) -> TopicRecommendation:
        prompt = f"""
        Recommend 5-10 key topics for learning {domain} at a {level} level.
        Output as a JSON object: {{ "topics": ["Topic 1", "Topic 2", ...] }}
        """
        try:
            response = model.generate_content(prompt)
            json_str = AIService._clean_json_response(response.text)
            data = json.loads(json_str)
            return TopicRecommendation(**data)
        except Exception as e:
             raise ValueError(f"Failed to recommend topics: {e}")

    @staticmethod
    async def map_learning_outcomes(description: str) -> LearningOutcomes:
        prompt = f"""
        Generate specific learning outcomes based on this course description:
        "{description}"
        Output as a JSON object: {{ "outcomes": ["Outcome 1", "Outcome 2", ...] }}
        """
        try:
            response = model.generate_content(prompt)
            json_str = AIService._clean_json_response(response.text)
            data = json.loads(json_str)
            return LearningOutcomes(**data)
        except Exception as e:
            raise ValueError(f"Failed to map outcomes: {e}")
