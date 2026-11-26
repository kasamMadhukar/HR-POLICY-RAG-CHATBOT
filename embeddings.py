from langchain_community.embeddings import JinaEmbeddings
import config

def get_embeddings_model():
    return JinaEmbeddings(model_name=config.EMBEDDINGS_MODEL_NAME)