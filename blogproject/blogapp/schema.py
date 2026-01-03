#  defines how you want it to interact, your quries and mutation


import strawberry
from typing import List
from .models import BlogPost
from .types import BlogPostType


# Query
# GET or READ
@strawberry.type
class Query:
    @strawberry.field
    def blogposts(self, title:str=None) -> List[BlogPostType]:
        if title:
            blog = BlogPost.objects.filter(title=title)
            return blog
        return BlogPost.objects.all()
    
    @strawberry.field
    def blogpostByLimit(self, limit:int) -> List[BlogPostType]:
        blogs = BlogPost.objects.all()[0:limit]
        return blogs




# Mutation
# Create, Update, Delete
# POST, PUT, PATCH, DELETE


@strawberry.type
class Mutation:
    @strawberry.field
    def create_blogpost(self, title:str, author:str, message:str) -> BlogPostType:
        blog =  BlogPost(title=title, author=author, message=message)
        blog.save()
        return blog
    
    @strawberry.field
    def update_blogpost(self, id:int,  title:str, author:str, message:str) -> BlogPostType:
        blog = BlogPost.objects.get(id=id)
        blog.author = author
        blog.message = message
        blog.title = title
        blog.save()
        return blog

    @strawberry.field
    def delet_blogpost(self, id:int) -> bool:
        blog = BlogPost.objects.get(id=id)
        blog.delete()
        return True


# Define a Schema
schema = strawberry.Schema(query=Query, mutation=Mutation)