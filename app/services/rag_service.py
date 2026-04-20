from app.services.embedding_service import get_embedding
from app.services.vector_store import search_documents
from app.services.llm_service import generate_answer


def ask_question(question:str) -> str:

    query_vectory = get_embedding(question)
    docs = search_documents(query_vectory)
    context = " ".join(docs)
    answer = generate_answer(context, question)
    return answer
    






