import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.llms import Ollama

# ===== 1️⃣ 初始化模型 =====
llm = Ollama(model="qwen2.5:7b")

# ===== 2️⃣ 加载知识库 =====
docs = []
folder = "E:/AI/knowledge"

for file in os.listdir(folder):
    path = os.path.join(folder, file)

    if file.endswith(".pdf"):
        loader = PyPDFLoader(path)
        docs.extend(loader.load())

    elif file.endswith(".txt"):
        loader = TextLoader(path, encoding="utf-8")
        docs.extend(loader.load())

# ===== 3️⃣ 文本切分 =====
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(docs)

print(f"✅ 已加载 {len(chunks)} 个知识片段")

# ===== 4️⃣ 问答循环 =====
while True:
    query = input("\n你：")

    # 简单检索（先用前几个，保证稳定）
    relevant_docs = chunks[:3]

    context = "\n\n".join([doc.page_content for doc in relevant_docs])

    prompt = f"""
你是电气工程考研老师，请基于提供的资料回答问题。

【资料】
{context}

【问题】
{query}

【要求】
1. 先结合资料回答
2. 再用通俗语言解释
3. 尽量贴合考研风格
"""

    answer = llm.invoke(prompt)

    print("\n📘 回答：\n")
    print(answer)
