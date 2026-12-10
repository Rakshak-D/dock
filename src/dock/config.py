from dotenv import load_dotenv
from os import environ
load_dotenv()

base_url=environ["BASE_URL"]
db_username=environ["DB_USER"],
db_port=environ["DB_PORT"],
db_password=environ["DB_PASSWORD"],
db_host=environ["DB_HOST"],
db_name=environ["DB_NAME"]
model_name=environ["GROQ_MODEL"]
llm_api_key=["GROQ_API_KEY"]