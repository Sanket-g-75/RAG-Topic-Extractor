from langchain_community.document_loaders import PyPDFLoader


def loader(path):
    loader = PyPDFLoader(file_path=path)

    return loader