import os
from mcp.server import Server
from google.oauth2 import service_account
import google.generativeai as genai

# Load service account
creds = service_account.Credentials.from_service_account_file(
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"],
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)

genai.configure(credentials=creds)

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    tools={"google_search": {}}
)

server = Server("gemini-mcp")

@server.tool(
    name="gemini_websearch",
    description="Ask Gemini LLM with Google web search",
    input_schema={
        "type": "object",
        "properties": {
            "query": {"type": "string"}
        },
        "required": ["query"]
    }
)
async def gemini_search(query: str):
    try:
        response = model.generate_content(
            query,
            safety_settings={"HARASSMENT": "block-none"},
        )
        return {"response": response.text}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    server.run_stdio()
