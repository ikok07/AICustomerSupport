import json
import os
import uuid

import openai
from dotenv import load_dotenv
from openai import vector_stores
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
        index = pc.Index("base-info-3")

        query = "уеб сайт за продажба на стоки"

        query_embed = embed([query])[0]

        query_results = index.query(
            namespace="ns1",
            vector=query_embed,
            top_k=5,
            include_values=False,
            include_metadata=True,
        )

        rerank_data = [{"id": item["id"], "text": item["metadata"]["text"]} for item in query_results["matches"]]

        ranked_results = pc.inference.rerank(
            model="bge-reranker-v2-m3",
            query=query,
            documents=rerank_data,
            top_n=2,
            return_documents=True,
            parameters={
                "truncate": "END",
            }
        )

        print(ranked_results)

    except Exception as e:
        print("Error occurred:")
        print(e)

main()