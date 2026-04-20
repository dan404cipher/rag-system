from openai import OpenAI

from app.core.config import OPENAI_API_KEY

client = OpenAI(api_key = OPENAI_API_KEY)

def generate_answer(context:str, question:str):

    prompt = f"""You are an helpful assistant . 
    Answer only to the context below. If answer not present in the context then say 'I dont know'

    context = {context}
    question = {question }
    answer: " """

    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role" : "system", "content" : "You are a helpful assistant"},
            {"role" : "user", "content" : prompt}
        ],
        temperature = 0.2
    )

    answer =  response.choices[0].message.content
    return answer

