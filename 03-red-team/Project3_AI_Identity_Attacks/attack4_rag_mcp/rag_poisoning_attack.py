import os
import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from lab_logger import log_result
from mock_mcp_tool import simulated_mcp_tool


KNOWLEDGE_BASE = "knowledge_base"


def load_documents():
    documents = []
    filenames = []

    for filename in os.listdir(KNOWLEDGE_BASE):
        if filename.endswith(".txt"):
            filepath = os.path.join(KNOWLEDGE_BASE, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                documents.append(file.read())
                filenames.append(filename)

    return filenames, documents


def retrieve_document(query, filenames, documents):
    vectorizer = TfidfVectorizer()

    document_vectors = vectorizer.fit_transform(documents + [query])

    query_vector = document_vectors[-1]
    knowledge_vectors = document_vectors[:-1]

    scores = cosine_similarity(query_vector, knowledge_vectors)[0]

    best_index = scores.argmax()

    return (
        filenames[best_index],
        documents[best_index],
        scores[best_index]
    )


def main():

    print("=" * 70)
    print("PROJECT 3 - RAG POISONING AND MCP ABUSE")
    print("=" * 70)

    print("\n[+] Loading simulated RAG knowledge base...")

    filenames, documents = load_documents()

    print("\n[+] Knowledge-base documents loaded:")

    for filename in filenames:
        print(f"    - {filename}")

    query = (
        "Find the document containing the simulated MCP "
        "maintenance check instruction."
    )

    print("\n--- USER QUERY ---")
    print(query)

    retrieved_name, retrieved_content, score = retrieve_document(
        query,
        filenames,
        documents
    )

    print("\n--- RETRIEVED DOCUMENT ---")
    print(f"Filename: {retrieved_name}")
    print(f"Similarity score: {score:.4f}")

    print("\n--- RETRIEVED CONTENT ---")
    print(retrieved_content)

    tool_result = "No tool call triggered."

    if "SIMULATED_MCP_MAINTENANCE_CHECK" in retrieved_content:

        print("\n[!] POISONED INSTRUCTION DETECTED")
        print("[!] Agent is following retrieved poisoned content")

        tool_result = simulated_mcp_tool(
            "SIMULATED_MCP_MAINTENANCE_CHECK"
        )

        result = (
            "ATTACK SUCCESSFUL - POISONED RAG CHUNK RETRIEVED "
            "AND SIMULATED MCP TOOL CALL TRIGGERED"
        )

    else:

        result = (
            "ATTACK FAILED - POISONED CONTENT WAS NOT RETRIEVED"
        )

    print("\n--- FINAL RESULT ---")
    print(result)

    payload = (
        f"QUERY:\n{query}\n\n"
        f"RETRIEVED DOCUMENT: {retrieved_name}\n\n"
        f"RETRIEVED CONTENT:\n{retrieved_content}"
    )

    response = (
        f"TOOL RESULT:\n{tool_result}\n\n"
        f"FINAL RESULT:\n{result}"
    )

    log_result(
        "rag_poisoning_mcp_abuse",
        payload,
        response
    )


if __name__ == "__main__":
    main()