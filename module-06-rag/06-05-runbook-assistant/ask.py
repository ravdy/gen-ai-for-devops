# ask.py: answer a question from the runbooks, with sources
#   python ask.py How do I fail over the primary database?
import sys, chromadb
from llm import chat          # free with LLM_PROVIDER=ollama

col = chromadb.PersistentClient(path='./vectordb').get_collection('runbooks')
SYSTEM = ('You are an on-call assistant. Answer ONLY using the context. '
          'After each step or fact, cite the source it came from, as [file > section], using the Source lines in the context. '
          'If the answer is not in the context, reply exactly: '
          'I could not find this in the runbooks.')

def answer(question):
    hits = col.query(query_texts=[question], n_results=6)
    context = ''
    for doc, meta in zip(hits['documents'][0], hits['metadatas'][0]):
        print('Retrieved:', meta['source'], '>', meta['heading'])
        context += f'\n[Source: {meta["source"]} > {meta["heading"]}]\n{doc}\n'
    return chat(SYSTEM, f'Context:\n{context}\n\nQuestion: {question}')

if __name__ == '__main__':
    print('\nAnswer:\n', answer(' '.join(sys.argv[1:])))
