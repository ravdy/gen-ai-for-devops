# ingest.py: split runbooks by heading and store them in the vector database.
# Runs as its own job (Kubernetes Job or CronJob), not at app startup.
import os, re, pathlib, chromadb

DOCS_DIR = os.getenv('DOCS_DIR', 'docs')
DB_PATH = os.getenv('VECTORDB_PATH', './vectordb')
col = chromadb.PersistentClient(path=DB_PATH).get_or_create_collection('runbooks')

ids, docs, metas = [], [], []
for path in sorted(pathlib.Path(DOCS_DIR).glob('*.md')):
    for i, section in enumerate(re.split(r'\n(?=## )', path.read_text())):
        heading = section.splitlines()[0].lstrip('# ').strip()
        ids.append(f'{path.stem}-{i}')
        docs.append(section)
        metas.append({'source': path.name, 'heading': heading})

col.upsert(ids=ids, documents=docs, metadatas=metas)
print(f'Stored chunks: {col.count()} from {DOCS_DIR} into {DB_PATH}')
