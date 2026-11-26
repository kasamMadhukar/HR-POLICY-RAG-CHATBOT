from langchain.tools import tool
def create_search_tool(retriever):
    @tool
    def search_hr_policy(question:str)->str:
        "Search HR policy documents to answer employee questions"
        matching_chunk=retriever.invoke(question)
        return "\n\n".join(chunk.page_content for chunk in matching_chunk)
    return search_hr_policy
    