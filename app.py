import uvicorn
from fastapi import FastAPI , Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.openaillm import OpenAILLM

import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

## API'S

@app.post("/blogs")
## Whenever I pass a POST then I should be able to retrieve key-value pairs
async def create_blogs(request:Request):
    data = await request.json()
    topic = data.get("topic" , "") ## Either give topic or empty value
    language = data.get("language", '')


    ## get the LLM object
    openaillm = OpenAILLM()
    llm = openaillm.get_llm()

    ## get the graph
    graph_builder = GraphBuilder(llm)
    if topic and language: 
        graph = graph_builder.setup_graph(usecase="language")
        ## so that we can assign {current_language} in blog_node.py
        state = graph.invoke({"topic":topic , "current_language":language.lower()})

    elif topic:
        graph = graph_builder.setup_graph(usecase="topic")
        ## so that we can assign {topic} in blog_node.py
        state = graph.invoke({"topic":topic}) 

    return {"data":state}

if __name__ == "__main__":
    uvicorn.run("app:app" , host = "0.0.0.0" , port = 8000 , reload=True)