r={
    "hello": "hello welcome! how are you",
    "fine":"ok!what can i do for you today? ,ask me something",
    "what is your name":"my name is AI chatbot. you good name?",
    "can you guss":"lucky",
    "ho good":"welcome"

}
print("AI CHATBOT STARTED!!")
print("type exit to stop the chatbot")
while True:
    user_input=input("you:")
    clean=user_input.lower().strip()
    if(user_input=="exit"):
        break
    a=r.get(clean,"thank you for using")
    print("boat:",a)



