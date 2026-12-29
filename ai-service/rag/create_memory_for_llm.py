

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Project paths
BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = BASE_DIR / "knowledge"
FAISS_DIR = BASE_DIR / "faiss_index"


def main():

    print("=" * 55)
    print("MEDICAL REPORT AI - KNOWLEDGE BASE CREATION")
    print("=" * 55)

    # Step 1: Find all PDFs
    pdf_files = sorted(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in: {PDF_DIR}")
        return

    print(f"\nFound {len(pdf_files)} PDF files.")

    documents = []
    failed_files = []

    # Step 2: Read PDFs
    for pdf_path in pdf_files:

        print(f"\nReading: {pdf_path.name}")

        try:
            loader = PyPDFLoader(str(pdf_path))
            pages = loader.load()

            valid_pages = []

            for page in pages:

                # Ignore empty pages
                if not page.page_content.strip():
                    continue

                # Preserve source information
                page.metadata["source"] = str(pdf_path)
                page.metadata["file_name"] = pdf_path.name

                valid_pages.append(page)

            documents.extend(valid_pages)

            print(f"  Pages extracted: {len(valid_pages)}")

        except Exception as error:
            failed_files.append(pdf_path.name)
            print(f"  ERROR reading PDF: {error}")

    # Step 3: Check extracted documents
    if not documents:
        print("\nNo readable PDF text was found.")
        return

    print("\n" + "=" * 55)
    print(f"Total readable pages: {len(documents)}")
    print("=" * 55)

    # Step 4: Split text into chunks
    print("\nSplitting documents into text chunks...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        print("No text chunks were created.")
        return

    print(f"Total text chunks created: {len(chunks)}")

    # Step 5: Create embeddings
    print("\nLoading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 6: Create FAISS database
    print("\nCreating FAISS vector database...")

    vector_db = FAISS.from_documents(
        chunks,
        embeddings
    )

    # Step 7: Save database
    FAISS_DIR.mkdir(parents=True, exist_ok=True)

    vector_db.save_local(str(FAISS_DIR))

    # Step 8: Final summary
    print("\n" + "=" * 55)
    print("SUCCESS! KNOWLEDGE BASE CREATED")
    print("=" * 55)

    print(f"PDF files found: {len(pdf_files)}")
    print(f"PDF files successfully read: {len(pdf_files) - len(failed_files)}")
    print(f"Readable pages: {len(documents)}")
    print(f"Text chunks: {len(chunks)}")
    print(f"FAISS location: {FAISS_DIR}")

    if failed_files:
        print("\nPDF files that could not be processed:")
        for filename in failed_files:
            print(f"- {filename}")

    print("\nYour medical knowledge database is ready!")


if __name__ == "__main__":
    main()
