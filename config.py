import os
from dotenv import load_dotenv
from openai import OpenAI


workpath = os.path.dirname(os.path.abspath(__file__))

load_dotenv(dotenv_path=os.path.join(workpath, 'data/.env'))

GRANDES_TELEGRAM_KEY = os.getenv('GRANDES_TELEGRAM_KEY')
OPENAI_KEY = os.getenv('OPENAI_KEY')

DB_USER = os.getenv('DB_USER')
DB_HOST = os.getenv('DB_HOST') 
DB_PASS = os.getenv('DB_PASS')

OPENAI_MODEL = "gpt-5"
OPENAI_MODEL_VISION = "gpt-5"

openai_client = OpenAI(
  api_key=OPENAI_KEY
)