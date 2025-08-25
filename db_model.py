import sqlite3
import secrets
import string
import uuid


def generate_password(length=20):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password


def h(func: str = None) -> str:
    #TODO make help fucktion
    DEFAULT = 'def'
    if not func:
        return DEFAULT
    return func


def create(name: str = None, password: str = None, status: bool = True) -> str:
    if not name:
        name = uuid.uuid4().hex
    if not password:
        password = generate_password
    status = 'active' if status else 'disable'
    try:
        connection = sqlite3.connect('test.db')
        cursor = connection.cursor()
        cursor.execute(f"INSERT INTO User (name, password, status) VALUES ({name}, {password}, {status});")
        connection.commit()
        connection.close()
        return f'status: successful\n\tname: {name}\n\tname: {password}'
    except:
        return 'status: error'


def read(attributes: list = ['id', 'name', 'password', 'status'], sort_column: str = None, sort: bool = False) -> list:
    try:
        connection = sqlite3.connect('test.db')
        cursor = connection.cursor()
        cursor.execute(
            f"SELECT {', '.join(attributes)} "
            f"FROM User "
            f"ORDER BY {sort_column} {'DESC' if sort else 'ASC'}"
        ) if sort_column else cursor.execute(
            f"SELECT {', '.join(attributes)} "
            f"FROM User "
        )
        data = cursor.fetchall()
        connection.close()
    except:
        data = list('error')
    return data


def update(selecter: dict, setter: dict, limit: int = None) -> str:
    #TODO ограничения по selecter
    try:
        connection = sqlite3.connect('test.db')
        cursor = connection.cursor()
        cursor.execute(
            f"UPDATE User "
            f"SET {', '.join(f'{k} = {w}' for k, w in setter.items())} "
            f"WHERE {' AND '.join(f'{k} = {w}' for k, w in selecter.items())}"
            f"LIMIT {limit}"
        ) if limit else cursor.execute(
            f"UPDATE User "
            f"SET {', '.join(f'{k} = {w}' for k, w in setter.items())} "
            f"WHERE {' AND '.join(f'{k} = {w}' for k, w in selecter.items())}"
        )
        connection.commit()
        connection.close()
        return 'status: successful'
    except:
        return 'status: error'


def delete(selecter: dict = None, limit: int = None) -> str:
    try:
        connection = sqlite3.connect('test.db')
        cursor = connection.cursor()
        if not selecter and input('confirm to DELETE ALL (y/n):\t') == 'y':
            cursor.execute('DELETE FROM User;')
        else:
            cursor.execute(
                f"DELETE FROM User "
                f"WHERE {' AND '.join(f'{k} = {w}' for k, w in selecter.items())};"
                f"LIMIT {limit}"
            ) if limit else cursor.execute(
                f"DELETE FROM User "
                f"WHERE {' AND '.join(f'{k} = {w}' for k, w in selecter.items())};"
            )
        connection.commit()
        connection.close()
        return 'status: successful'
    except:
        return 'status: error'