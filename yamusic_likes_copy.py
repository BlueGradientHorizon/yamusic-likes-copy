import sys
from urllib.parse import urlparse
from yandex_music import Client

def parse_url(playlist_url):
    parsed_url = urlparse(playlist_url)
    if parsed_url.hostname != "music.yandex.ru":
        print("incorrect hostname (only music.yandex.ru)")
        sys.exit(-1)
    
    path_parts = [s for s in parsed_url.path.split("/") if s]
    
    # New format: /playlists/<uuid>
    if path_parts[0] == "playlists":
        return {"type": "new", "uuid": path_parts[1]}
    # Old format: /users/<user>/playlists/<playlist_id>
    elif path_parts[0] == "users" and len(path_parts) >= 4 and path_parts[2] == "playlists":
        return {"type": "old", "user": path_parts[1], "kind": path_parts[3]}
    else:
        print("incorrect url format")
        sys.exit(-1)

def main():
    if len(sys.argv) == 3:
        playlist_url = sys.argv[1]
        parsed_url = parse_url(playlist_url)
        token = sys.argv[2]
    else:
        playlist_url = input("enter url (new format: https://music.yandex.ru/playlists/<uuid> or old format: https://music.yandex.ru/users/<user>/playlists/<playlist_id>): ")
        parsed_url = parse_url(playlist_url)
        token = input("enter token: ")

    client = Client(token).init()
    
    if parsed_url["type"] == "new":
        playlist = client.playlist(parsed_url["uuid"])
    else:
        playlist = client.users_playlists(parsed_url["kind"], parsed_url["user"])

    client.users_likes_tracks_add([t.id for t in playlist.tracks])
    print("added")

if __name__ == "__main__":
    main()
