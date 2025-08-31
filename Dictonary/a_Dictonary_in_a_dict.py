"""You can nest a dictionary inside another dictionary, but your code can get 
complicated quickly when you do.

for example: """

users = {
    'aeinstein' : {
        "first" : "albert",
        "last" :'einstine',
        "location" : 'princeton',
    },

    'mehta550' : {
         "first" : "vishal",
        "last" :'kumar',
        "location" : 'Bihar',
    },
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location}")