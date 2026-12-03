# ingest.py: split runbooks by heading and store them in a local Chroma vector database
import re, pathlib, chromadb

client = chromadb.PersistentClient(path='./vectordb')
col = client.get_or_create_collection('runbooks')

ids, docs, metas = [], [], []
for path in pathlib.Path('sample-docs').glob('*.md'):
    text = path.read_text()
    # split at level-2 headings, keep the heading with its section
    sections = re.split(r'\n(?=## )', text)
    for i, section in enumerate(sections):
        heading = section.splitlines()[0].lstrip('# ').strip()
        ids.append(f'{path.stem}-{i}')
        docs.append(section)
        metas.append({'source': path.name, 'heading': heading})

col.upsert(ids=ids, documents=docs, metadatas=metas)
print('Stored chunks:', col.count())
