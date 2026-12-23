"""secret_places.py - report which credential files exist, never their contents."""
import pathlib

PLACES = ["~/.npmrc", "~/.pypirc", "~/.aws/credentials", "~/.ssh/id_ed25519",
          "~/.ssh/id_rsa", "~/.config/gh/hosts.yml", "~/.kube/config",
          "~/.docker/config.json", "~/.git-credentials", ".env"]

def present(places=PLACES):
    return [p for p in places if pathlib.Path(p).expanduser().is_file()]

if __name__ == "__main__":
    for p in present():
        print(p)
