from livekit.jwt import AccessToken, grants

API_KEY = "APIMDiw5SoJUqCr"
API_SECRET = "GT4gDdoczGJepQxK7nnFNapRhTYzjZP0zer07CVX6k5"
ROOM = "jarvis"
IDENTITY = "ui-client"

# Create a room grant (permissions)
room_grant = grants.RoomGrant(room=ROOM)

# Create the access token
token = AccessToken(API_KEY, API_SECRET, grants=[room_grant], identity=IDENTITY)

# Output the JWT
print(token.to_jwt())