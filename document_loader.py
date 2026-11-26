from langchain_community.document_loaders import TextLoader
import config

def load_document(file_path:str=config.DATA_FILE_PATH):
    loader=TextLoader(file_path,encoding="utf-8")
    return loader.load()
