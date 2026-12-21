import os
from dotenv import load_dotenv
from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore

load_dotenv()

if __name__ == '__main__':
    print("loading...")
    loader = UnstructuredLoader(
        file_path="mediumblog1.txt",
        chuking_strategy="basic",
        max_character=1000000
    )
    document=loader.load()
    print("splitinng into chunks...")
    text_splitr=CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
    texts=text_splitr.split_documents(documents=document)
    print(f"creating {len(texts)} embedded chunks")
    embeddings=OpenAIEmbeddings(openai_api_key=os.environ.get("OPENAI_API_KEY"))
    print("stroing into pinecode (vector) db")
    PineconeVectorStore.from_documents(documents=texts,embedding=embeddings,index_name=os.environ.get("INDEX_NAME"))
    print("finish")