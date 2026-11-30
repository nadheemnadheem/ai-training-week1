import requests

response = requests.get("https://jsonplaceholder.typicode.com/users")

print(response.status_code)

users = response.json()

for user in users[:5]:
    print(user["id"],"-", user["name"], "-", user["email"])
    
new_post = {
    "title": "My first Api post",
    "body": "Learning REST API using Python",
    "userId": 1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post
)

print("POST:", response.status_code)
print("id:", response.json()["id"])

put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Post Content",
    "UserId": 1
}

response = requests.put(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=put_data
)

print("PUT:", response.status_code)

patch_data = {
    "titla": "Partially Updated Title"
}

response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=patch_data
)

print("PATCH:", response.status_code)

response = requests.delete(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print("DELETE:", response.status_code)

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/9999"
)

if response.status_code == 404:
    print("GET /posts/9999 -> 404 Not found")
    
    def explain_status(code):
        if code == 200:
            return "Request Successful"
        elif code == 201:
            return "Created Successfully"
        elif code == 400:
            return "Bad Request"
        elif code == 401:
            return "Unauthorized"
        elif code == 404:
            return "Not found"
        elif code == 500:
            return "Internal Server Error"
        
        print(explain_status(200))
        print(explain_status(201))
        print(explain_status(400))
        print(explain_status(401))
        print(explain_status(404))
        print(explain_status(500))