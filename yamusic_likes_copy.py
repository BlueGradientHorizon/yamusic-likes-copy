import sys
from urllib.parse import urlparse
from yandex_music import Client

def parse_url(playlist_url):
    parsed_url = urlparse(playlist_url)
    if parsed_url.hostname != "music.yandex.ru":
        print("incorrect hostname (only music.yandex.ru)")
        sys.exit(-1)
    parsed_url = [s for s in parsed_url.path.split("/") if s]
    if parsed_url[0] != "users" and parsed_url[2] != "playlists":
        print("incorrect url format")
        sys.exit(-1)
    return parsed_url

def main():
    parsed_url = ""

    if len(sys.argv) == 3:
        playlist_url = sys.argv[1]
        parsed_url = parse_url(playlist_url)
        token = sys.argv[2]
    else:
        playlist_url = input("enter url in format https://music.yandex.ru/users/<user>/playlists/<playlist_id>: ")
        parsed_url = parse_url(playlist_url)
        token = input("enter token: ")

    client = Client(token).init()
    playlist = client.users_playlists(parsed_url[3], parsed_url[1])

    client.users_likes_tracks_add([t.id for t in playlist.tracks])
    print("added")

if __name__ == "__main__":
    main()
