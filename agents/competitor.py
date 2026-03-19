from langchain.chat_models import init_chat_model

def get_competitor(model_name):
    return init_chat_model(
        model=f"groq:{model_name}",
        temperature=0
    )

def get_response(llm, prompt):
    response = llm.invoke(prompt)
    return response.content.strip()