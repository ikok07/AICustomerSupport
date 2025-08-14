import json
import os
import uuid

import openai
from dotenv import load_dotenv
from pinecone import Pinecone


def embed(data: list[str]) -> list[list[float]]:
    res = openai.embeddings.create(
        input=data,
        model="text-embedding-3-small",
        dimensions=1024
    )
    return [r.embedding for r in res.data]


def main():
    try:
        load_dotenv()
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        index = pc.Index("base-info")
        decoder = json.JSONDecoder()

        with open("imnextgen-info.json", "r", encoding="utf-8") as data_file:
            data: list[str] = decoder.decode(data_file.read())

        doc_embeds = embed(data)
        print(doc_embeds)
        vectors = []
        for data_item, embedding_item in zip(data, doc_embeds):
            vectors.append({
                "id": str(uuid.uuid4()),
                "values": embedding_item,
                "metadata": {"text": data_item}
            })

        index.upsert(
            vectors=vectors,
            namespace="ns1"
        )

    except Exception as e:
        print("Error occurred:")
        print(e)

main()