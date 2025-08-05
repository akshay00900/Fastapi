from fastapi.params import Body
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class PostInput(BaseModel):
    titlename: str
    author: str


@app.get("/")
def root():
    return{"Hello World !!"}   

@app.get("/posts")
def getpost():
    return{"message":"Hi Posts are ready for title"}

@app.post("/posts/ready")
def createposts():
    return{"message":"Hi Posts are ready for title "}

#Static Input - Input through API Call
@app.post("/createposts/ready/static")
def createposts_static(pl: dict = Body(...)):
    print(pl)
    return{"message":f"Hi Posts are ready for title - {pl['titlename']} by {pl['author']} is ready!"}

#Defined Input - Input through Method 
@app.post("/createposts/ready/defined")
def createposts(post: PostInput):
    return{"message":f"Hi Posts are ready for title - '{post.titlename}' by {post.author} is ready!"}






