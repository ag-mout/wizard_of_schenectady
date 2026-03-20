import config
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

docs = SimpleDirectoryReader(input_files=["./wizard_of_schenectady.md"]).load_data()
index = VectorStoreIndex.from_documents(docs)