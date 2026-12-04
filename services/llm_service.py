
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY, GEMINI_MODEL


def get_llm():

    if not GOOGLE_API_KEY:
        raise ValueError("Google API key is missing.")

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY
    )

    return llm


def get_response(prompt):

    llm = get_llm()
    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        return "".join(
            block.get("text", "")
            for block in response.content
            if isinstance(block, dict)
            and block.get("type") == "text"
        )

    return response.content


if __name__ == "__main__":

    response = get_response(
        "What is business analytics? Explain in simple words."
    )

    print(response)
