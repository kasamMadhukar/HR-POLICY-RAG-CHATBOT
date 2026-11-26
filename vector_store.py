from langchain_community.vectorstores import FAISS
import config
import os
from embeddings import get_embeddings_model

def build_vector_store(chuncks):
    embedding_model=get_embeddings_model()
    return FAISS.from_documents(chuncks,embedding_model)

def save_vector_store(vectore_store,path:str=config.VECTOR_STORE_PATH)->None:
    vectore_store.save_local(path)

def load_vector_store(path:str=config.VECTOR_STORE_PATH):
    embedding_model=get_embeddings_model()
    return FAISS.load_local(path,embedding_model,allow_dangerous_deserialization=True)

def vector_store_exists(path:str=config.VECTOR_STORE_PATH)-> bool:
    return os.path.exists(os.path.join(path,"index.faiss"))

def get_retriever(vector_store,k:int=config.TOP_K_RESULTS):
    return vector_store.as_retriever(search_kwargs={"k":k})