from whoosh.index import create_in
from whoosh.fields import Schema, TEXT, ID
import os

schema = Schema(
    title=ID(stored=True, unique=True),
    content=TEXT(stored=True),
    path=ID(stored=True)
)

def create_index():
    if not os.path.exists("indexdir"):
        os.mkdir("indexdir")
    return create_in("indexdir", schema)


def add_document(ix, file_name, file_path, content):
    writer = ix.writer()

    writer.update_document(
        title=file_name,
        content=content,
        path=file_path
    )

    writer.commit()