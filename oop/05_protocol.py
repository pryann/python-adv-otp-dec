from typing import Protocol


class Database(Protocol):
    def connect(self) -> None: ...
    def close(self) -> None: ...
    def run_query(self) -> None: ...


class SQLDatabase:
    def connect(self) -> None:
        print("sql connect")

    def close(self) -> None:
        print("sql close")

    def run_query(self) -> None:
        print("sql run query")


class MongoDatabase:
    def connect(self) -> None:
        print("mongo connect")

    def close(self) -> None:
        print("mongo close")

    def run_query(self) -> None:
        print("mongo run query")


class BrokenDatabase:
    def connect(self):
        print("broken connect")


def connection(database: Database) -> None:
    database.connect()
    database.run_query()
    database.close()


connection(SQLDatabase())
connection(MongoDatabase())
connection(BrokenDatabase())
