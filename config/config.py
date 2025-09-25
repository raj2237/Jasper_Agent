import os 
from dotenv import load_dotenv 

load_dotenv()

OWM_API_KEY = os.getenv("OWM_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TODOIST_API_KEY = os.getenv("TODOIST_API_KEY")

