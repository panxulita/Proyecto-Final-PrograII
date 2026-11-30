
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker


engine = create_engine(
    "sqlite:///arriendos.db",
    echo=False
)


@event.listens_for(engine, "connect")
def activar_claves_foraneas(dbapi_connection, connection_record):

    cursor = dbapi_connection.cursor()

    cursor.execute("PRAGMA foreign_keys=ON")

    cursor.close()


Session = sessionmaker(
    bind=engine,
    expire_on_commit=False
)
