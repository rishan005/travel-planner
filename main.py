import os
from config import settings
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Session, select
from database import engine, users, message

#agno ai imports
from agno.agent import Agent
from agno.team import Team
from agno.tools.websearch import WebSearchTools
from agno.models.openrouter import OpenRouter


os.environ['OPENROUTER_API_KEY'] = settings.OPENROUTER_API_KEY
app = FastAPI()

travel_agent = Agent(
    name = 'travel agent',
    role = 'search information on transportation tickets in the website',
    description = 'you are a expert travel agent who knows all current ticket cost of plane,bus & every mode of transportstion',
    model =  OpenRouter(id = 'openrouter/free'),
    tools=[WebSearchTools()],
    instructions= ["Summarize 'https://www.ixigo.com/' to get information on trains, planes & buses also give the sources"],
    markdown = True
)

web_agent = Agent(
    name = 'web agent',
    role = 'find the information about a location give information about famous and trendy spots in the location',
    description = 'you are a expert location agent who knows all famous spot in that locations and trendy news about the location ',
    model =  OpenRouter(id = 'openrouter/free'),
    tools=[WebSearchTools()],
    markdown=True
)

agent_team =Team(
    members = [web_agent,travel_agent],
    model = OpenRouter(id = 'openrouter/free'),
    markdown= True
)

#---database dependancy---
def get_db ():
    with Session(engine) as session:
        yield session

#pydantic schemas
class UserSchema(BaseModel):
    username: str
    password: str

class ChatRequest(BaseModel):
    message:str

# api routes

@app.post('/register')
def register(user:UserSchema, db:Session = Depends(get_db)):
    existing_user = db.exec(select(users).where(users.username == user.username)).first()
    if existing_user:
        raise HTTPException(status_code=404,detail='Username already exists')
    new_user = users(username = user.username,password = user.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return{'message':'User registered sucessfully','user_id':new_user.u_id}

@app.post('/{username}/chat')
def chat(username:str,request:ChatRequest,db:Session=Depends(get_db)):
    #find user 
    user = db.exec(select(users).where(users.username == username)).first()
    if not user:
        raise HTTPException(status_code=404, detail='user not found')
    
#load history from Database
    chat_history = db.exec(
        select(message)
        .where(message.u_id == user.u_id)
        .order_by(message.timestamp)
    ).all()

    formatted_history = []
    for msg in chat_history:
        formatted_history.append({'role':msg.role,'content': msg.content})

    run_response = agent_team.run(request.message, stream=False)

    ai_content = run_response.content

    db.add(message(u_id=user.u_id,role='user',content=request.message))

    db.add(message(u_id=user.u_id,role='assistant',content=ai_content))

    db.commit()

    return {'response': ai_content}
