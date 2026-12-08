history = {

}

def add_history(user_id,role, content):

    if user_id not in history:
        history[user_id]= []

    prompt = {
        'role':role,
        'content':content
    }

    history[user_id].append(prompt)

    if len(history[user_id]) > 10:
        history[user_id] = history[user_id][2:]

def get_history(user_id):
    return history.get(user_id,[])

def History():
    print(history)





