from sentence_transformers import SentenceTransformer
import faiss, pickle, os 

model= SentenceTransformer('all-MiniLM-L6-v2')
index=faiss.IndexFlatL2(384)

def embed_and_store(chunks: list[str], session_id:str)->None:
    os.makedirs(f"store/{session_id}",exist_ok=True)
    vectors= model.encode(chunks)
    index.add(vectors)
    faiss.write_index(index,f"store/{session_id}/index.faiss")
    with open (f"store/{session_id}/index.pkl","wb") as file:
        pickle.dump(chunks, file)

    
def retrieve(query:str, session_id:str, top_k=5)-> list[str]:
    query_vector= model.encode([query])
    loaded_index=faiss.read_index(f"store/{session_id}/index.faiss")
    distances,positions=loaded_index.search(query_vector,top_k)
    with open(f"store/{session_id}/index.pkl","rb") as file:
        saved_chunks=pickle.load(file)
    similar_vectors=[]
    for position in positions[0]:
        similar_vectors.append(saved_chunks[position])
    return similar_vectors
    