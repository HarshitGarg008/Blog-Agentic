from src.states.blogstate import BlogState

class BlogNode:
    """
    A class to represent blogging
    """

    def __init__(self , llm):
        self.llm = llm

    ## this goes to title in blogstate.py
    def title_creation(self , state:BlogState):
        """
        Create the title of the blog
        """

        if "topic" in state and state["topic"]:
            prompt = """You are am expert blog content writer. 
                    Use markdown formatting. 
                    Generate a blog title for the {topic}. 
                    This title should be creative and SEO FRIENDLY
                    """

            system_message = prompt.format(topic = state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog":{"title":response.content}}

    ## this goes to content in blogstate.py
    def content_generation(self,state:BlogState):
            if "topic" in state and state["topic"]:
                system_prompt = """You are expert blog writer. Use Markdown formatting.
                Generate a detailed blog content with detailed breakdown for the {topic}"""
                system_message = system_prompt.format(topic=state["topic"])
                response = self.llm.invoke(system_message)
                return {"blog": {"title": state['blog']['title'], "content": response.content}}
