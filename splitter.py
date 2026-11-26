from langchain_text_splitters import RecursiveCharacterTextSplitter
import inspect

def split_into_chuncks(documents):

    print("CLASS:", RecursiveCharacterTextSplitter, flush=True)

    print("PARENT:", RecursiveCharacterTextSplitter.__mro__[1], flush=True)

    print("PARENT INIT:",
          inspect.signature(RecursiveCharacterTextSplitter.__mro__[1].__init__),
          flush=True)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    print("SPLITTER CREATED SUCCESSFULLY", flush=True)

    return splitter.split_documents(documents)