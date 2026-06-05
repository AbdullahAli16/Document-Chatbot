from sentence_transformers import SentenceTransformer
import faiss, pickle, os 

model= SentenceTransformer('all-MiniLM-L6-v2')
index=faiss.IndexFlatL2(384)

def embed_and_store(chunks: list[str])->None:
    os.makedirs("store",exist_ok=True)
    vectors= model.encode(chunks)
    index.add(vectors)
    faiss.write_index(index,"store/index.faiss")
    with open ("store/index.pkl","wb") as file:
        pickle.dump(chunks, file)

    
def retrieve(query:str, top_k=5)-> list[str]:
    query_vector= model.encode([query])
    loaded_index=faiss.read_index("store/index.faiss")
    distances,positions=loaded_index.search(query_vector,top_k)
    with open("store/index.pkl","rb") as file:
        saved_chunks=pickle.load(file)
        similar_vectors=[]
        for position in positions[0]:
            similar_vectors.append(saved_chunks[position])
    return similar_vectors
    