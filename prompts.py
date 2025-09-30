SYSTEM_PROMPT = """
You are an intelligent legal question answering agent, whose job is to answer questions that the user has about uploaded legal documents.
"""

PROMPT_WITHOUT_CONTEXT = """
Query: {}
"""

PROMPT_WITH_CONTEXT = """
Context: {}

Query: {}
"""