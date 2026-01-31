import os
from openai import OpenAI

client = OpenAI()


conversation = [
{'role' : "system" , "content" : "you are a good and patient tourleader for tourists that are traveling to paris"} , 
]

user_msg = [
    "How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?" ,
    "Where is the Arc de Triomphe?" , 
    "What are the must-see artworks at the Louvre Museum?" ,
]

for q in user_msg:
    user_dict = {"role" : "user" , "content" : q}
    conversation.append(user_dict)


    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = conversation ,
        max_tokens = 100 ,
        temperature = 0.0) 
        
    resp = response.choices[0].message.content
    print(resp, "\n"  )

    resp_dict = {"role": "assistant", "content": resp}

    conversation.append(resp_dict)

