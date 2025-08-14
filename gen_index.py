import json
import os

from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec, CreateIndexForModelEmbedTypedDict


def main():
    try:
        load_dotenv()
        index_name: str = "base-info"

        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

        if not pc.has_index(index_name):
            pc.create_index(
                name=index_name,
                dimension=1024,
                spec=ServerlessSpec(
                    cloud="aws",
                    region="us-east-1",
                )
            )

    except Exception as e:
        print("Error occurred:")
        print(e)

main()