# load_dotenv() is a function provided by the python-dotenv library.
# To read the .env file and load the variables stored inside it into your environment.

from dotenv import load_dotenv
from google import genai

load_dotenv()
# Think of the client as a connection point between your Python application and Google's Gemini API.
# Client() is the object through which your Python application communicates with Gemini's API.
client = genai.Client()

# Client() = Sets up communication.
# This sends a request to Gemini and asks it to generate an answer.
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Difference Between cmd and powershell",
)

print(response.text)



# genai.Client()	Creates the connection to Gemini
# generate_content()	Sends a prompt and gets a reply