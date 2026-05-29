from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA

load_dotenv()


loader = TextLoader(
    'data/paper_with_preprocessing.txt',
    encoding='utf-8'
)

pages = loader.load()


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

texts = text_splitter.split_documents(pages)


embedding_model = OpenAIEmbeddings()


vector_db = Chroma.from_documents(
    texts,
    embedding_model,
    persist_directory='./chroma_store'
)


retriever = vector_db.as_retriever()


llm = ChatOpenAI(
    model='gpt-4o',
    temperature=0.1,
)


qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)


while True:

    query = input('질문: ')

    if query == 'exit':
        break

    result = qa_chain.invoke(query)

    print(result['result'])