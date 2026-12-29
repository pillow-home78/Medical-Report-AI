

import os
from pathlib import Path

from openai import OpenAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "faiss_index"

# Use a chat-completion model available to your Hugging Face account.
# Set HF_MODEL_ID to override this default.
MODEL_ID = os.getenv(
    "HF_MODEL_ID",
    "Qwen/Qwen2.5-7B-Instruct",
)

PROMPT_TEMPLATE = """
You are a medical information assistant.

Answer the user's question using the retrieved context below.
If the answer is not in the context, clearly say you could not
find it in the available medical documents.
Do not invent medical facts or diagnose diseases.
Explain medical terms in simple language.
For personal medical interpretation, recommend consulting
a qualified healthcare professional.

Context:
{context}

Question:
{question}

Answer:
"""


def main():
    token = os.getenv("HF_TOKEN")

    if not token:
        print("HF_TOKEN is missing.")
        print('In PowerShell, set it using: $env:HF_TOKEN = "your_token"')
        return

    if not (DB_PATH / "index.faiss").exists():
        print(f"FAISS database not found: {DB_PATH}")
        print("Run create_memory_for_llm.py first.")
        return

    print("Loading medical knowledge database...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        str(DB_PATH),
        embeddings,
        allow_dangerous_deserialization=True,
    )

    # Hugging Face's OpenAI-compatible router
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=token,
    )

    print(f"\nMedical RAG chatbot ready! Model: {MODEL_ID}")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nAsk a medical question: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Chatbot closed.")
            break

        if not question:
            continue

        try:
            docs = db.similarity_search(question, k=3)

            context_parts = []
            for doc in docs:
                source = Path(
                    doc.metadata.get("source", "Unknown source")
                ).name
                page = doc.metadata.get("page")
                page_info = (
                    f", page {page + 1}" if page is not None else ""
                )
                context_parts.append(
                    f"Source: {source}{page_info}\n{doc.page_content}"
                )

            context = "\n\n".join(context_parts)

            prompt = PROMPT_TEMPLATE.format(
                context=context,
                question=question,
            )

            response = client.chat.completions.create(
                model=MODEL_ID,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Answer only from the provided medical context. "
                            "Do not make up facts."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.2,
                max_tokens=512,
            )

            answer = response.choices[0].message.content
            print("\nAnswer:\n")
            print(answer or "The model returned an empty answer.")

            print("\nRetrieved sources:")
            for doc in docs:
                source = doc.metadata.get("source", "Unknown source")
                page = doc.metadata.get("page")
                if page is not None:
                    print(f"- {source}, page {page + 1}")
                else:
                    print(f"- {source}")

        except Exception as error:
            print(f"\nRequest failed: {error}")
            print(
                "Check that the selected model is available through "
                "your Hugging Face router and your token has access."
            )


if __name__ == "__main__":
    main()

