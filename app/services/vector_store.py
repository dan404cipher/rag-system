import math

from app.services.embedding_service import get_embedding

documents = []

def add_documents(texts: list[str]):
    for text in texts:
        embedding = get_embedding(text)
        documents.append(
            {
                'text': text,
                'embedding': embedding

            }
        )
        
def cosine_similarity(vec1, vec2):
    dot_product = sum(a*b for a, b in zip(vec1, vec2))

    norm1 = math.sqrt(sum(a * a for a in vec1 ))
    norm2 = math.sqrt(sum(b * b for b in vec2))

    return dot_product/(norm1 * norm2)

def search_documents(query_vector, top_k: int = 2):

    if not documents:
        return []

    scored_docs = []

    for doc in documents:
        score = cosine_similarity(query_vector, doc['embedding'])
        scored_docs.append((score, doc['text']))

    scored_docs.sort(scored_docs, key = lambda x: x[0], reverse = True )    
    return [text for _, text in scored_docs[:top_k]]    


def initialize_store():

    sample_docs = [
        "RAG stands for Retrieval Augmented Generation.",
        "It is a technique that combines information retrieval with language models.",
        "RAG helps to improve the accuracy of language models by providing them with relevant information.",
        "RAG is used in various applications such as chatbots, question answering systems, and text summarization.",
        "RAG is a powerful technique that can be used to improve the performance of language models.",
    ]

    add_documents(sample_docs)








