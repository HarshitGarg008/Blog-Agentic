from typing import TypedDict ## output in form of key-value pair
from pydantic import BaseModel , Field ## structured output

class Blog(BaseModel):
    title:str = Field(description="the title of the blog post")
    content:str = Field(description="The main content of the Blof Post")


class BlogState(TypedDict):
    topic:str
    blog:Blog
    current_language:str