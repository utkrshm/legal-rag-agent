import os
from groq import Groq

# from llmware.agents import LLMfx
# from llmware.prompts import Prompt
# from llmware.models import ModelCatalog, PromptCatalog
# from llmware.setup import Setup
# from llmware.configs import LLMWareConfig
from llmware.retrieval import Query
from llmware.library import Library
from llmware.status import Status

from typing import List, Dict

from prompts import SYSTEM_PROMPT, PROMPT_WITH_CONTEXT, PROMPT_WITHOUT_CONTEXT

from dotenv import load_dotenv
load_dotenv()

LIBRARY_NAME = os.getenv("LIBRARY_NAME", "legal_library")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
VECTOR_DB = os.getenv("VECTOR_DB", "faiss")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "mini-lm-sbert")

global client
client = Groq()

global chat_history
chat_history: List[Dict] = [ {"role": "system", "content": SYSTEM_PROMPT} ]

def create_legal_library(library_name: str, folder_path: str):
    library = Library().create_new_library(library_name)

    if folder_path.startswith("."):
        folder_path = os.path.join(os.path.curdir, folder_path)

    # Add documents to library
    print(f"Adding {folder_path} to the library")
    library.add_files(folder_path)
    print("Added documents to your library")

    # Generate embeddings
    print(f"Converting the documents in the library to vector embeddings in {VECTOR_DB} using {EMBEDDING_MODEL}")
    embedding_status = library.install_new_embedding(embedding_model_name=EMBEDDING_MODEL, vector_db=VECTOR_DB)
    if not embedding_status:
        print(f"Error: Embedding generation failed for model '{EMBEDDING_MODEL}' with vector db '{VECTOR_DB}'")
        return

    # Check the embedding status
    update = Status().get_embedding_status(library_name, EMBEDDING_MODEL)
    print("Embedding Complete - Status check at end of embedding: ", update)

    return library


def get_chat_response(query, context: dict | str | None = None):
    if not context: prompt = PROMPT_WITHOUT_CONTEXT.format(str(query))
    else:
        prompt = PROMPT_WITH_CONTEXT.format(str(context), query)
    
    
    response = client.chat.completions.create(
        messages=chat_history + [{"role": "user", "content": prompt}],
        model=GROQ_MODEL,
        max_completion_tokens=800,
        # reasoning_effort='low',
        temperature=0.0
    ).choices[0].message.content

    # Not appending context to the chat history to preserve rate limits
    chat_history.append({"role": "user", "content": PROMPT_WITHOUT_CONTEXT.format(str(query))})    
    chat_history.append({"role": "assistant", "content": response})
    
    return str(response)


def get_response(query, library_name):
    library = Library().load_library(library_name)
    if not library:
        print(f"Library with name {library_name} does not exist, creating one...")
        library = create_legal_library(library_name, docs_path)

    results = Query(library).semantic_query(query)
    results = [result['text'] for result in results]
    
    return get_chat_response(query, results)


if __name__ == "__main__":
    docs_path = input("Enter the path to your documents (default ./docs/): ")
    if not docs_path: docs_path = "./docs/"

    library = Library().load_library(LIBRARY_NAME)
    
    while True:
        request = input("You: ")
        print("Assistant: ", get_response(request, LIBRARY_NAME))
