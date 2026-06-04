import os
import sys
import requests

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://your-api.com")

if not API_KEY:
    raise Exception("set API_KEY env var")

def headers():
    return {"Authorization": f"Bearer {API_KEY}"}

def list_files(path="/"):
    r = requests.get(
        f"{BASE_URL}/files/list",
        headers=headers(),
        params={"path": path}
    )
    return r.json()

def download(remote_path, local_path):
    r = requests.get(
        f"{BASE_URL}/files/download",
        headers=headers(),
        params={"path": remote_path},
        stream=True
    )

    if r.status_code != 200:
        print("error", r.text)
        return

    os.makedirs(os.path.dirname(local_path) or ".", exist_ok=True)

    with open(local_path, "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)

    print("downloaded", local_path)

def delete(remote_path):
    r = requests.post(
        f"{BASE_URL}/files/delete",
        headers=headers(),
        json={"path": remote_path}
    )
    print(r.text)

def mkdir(remote_path):
    r = requests.post(
        f"{BASE_URL}/files/mkdir",
        headers=headers(),
        json={"path": remote_path}
    )
    print(r.text)

def main():
    if len(sys.argv) < 2:
        print("list download delete mkdir")
        return

    cmd = sys.argv[1]

    if cmd == "list":
        path = sys.argv[2] if len(sys.argv) > 2 else "/"
        print(list_files(path))

    elif cmd == "download":
        download(sys.argv[2], sys.argv[3])

    elif cmd == "delete":
        delete(sys.argv[2])

    elif cmd == "mkdir":
        mkdir(sys.argv[2])

    else:
        print("unknown cmd")

if __name__ == "__main__":
    main()
