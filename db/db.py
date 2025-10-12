from plyvel import DB

ID_KEY = "id".encode()


def get_next_id(db: DB) -> int:
    prev_id = db.get(ID_KEY, default="0".encode())

    new_id = int(prev_id.decode()) + 1
    db.put(ID_KEY, str(new_id).encode())

    return new_id


def put_short_url(db: DB, url: str, short_url: str) -> None:
    db.put(short_url.encode(), url.encode())


def get_long_url(db: DB, short_url: str) -> str:
    long_url = db.get(short_url.encode())

    if long_url is None:
        return long_url

    return long_url.decode()
