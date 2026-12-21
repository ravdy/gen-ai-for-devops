# ask.py: answer a question from the runbooks, with citations (from Module 6)
import os, chromadb
from llm import chat

NOT_FOUND = 'I could not find this in the runbooks.'
SYSTEM = ('You are an on-call assistant. Answer ONLY using the context. '
          'After each step or fact, cite the source it came from, as [file > section], using the Source lines in the context. '
          f'If the answer is not in the context, reply exactly: {NOT_FOUND}')

def collection():
    return chromadb.PersistentClient(path=os.getenv('VECTORDB_PATH', './vectordb')).get_collection('runbooks')

def retrieve(question, k=int(os.getenv('TOP_K', '6'))):
    hits = collection().query(query_texts=[question], n_results=k)
    return ''.join(f'\n[Source: {m["source"]} > {m["heading"]}]\n{d}\n'
                   for d, m in zip(hits['documents'][0], hits['metadatas'][0]))

def answer(question):
    return chat(SYSTEM, f'Context:\n{retrieve(question)}\n\nQuestion: {question}')
