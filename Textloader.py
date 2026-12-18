from langchain_community.document_loaders import TextLoader

loader = TextLoader("notes.txt")
documents = loader.load()


print("Loaded documents:")
#print(documents)

print("\nDocument content:")
print("Number of documents loaded:", len(documents))
#for doc in documents:
#    print(doc.page_content)


'''
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
'''

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
splits = splitter.split_documents(documents)

for split in splits:
    print(split.page_content)

