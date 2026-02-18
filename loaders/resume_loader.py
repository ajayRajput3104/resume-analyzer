from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
)
from pathlib import Path
from langchain_core.documents import Document

class ResumeLoader:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found:{self.file_path}")
    def load(self):
        try:
            ext=self.file_path.suffix.lower()
            if ext==".pdf":
                loader = PyPDFLoader(str(self.file_path))
            elif ext==".txt":
                loader = TextLoader(str(self.file_path))
            elif ext in [".doc","docx"]:
                loader = UnstructuredWordDocumentLoader(str(self.file_path))

            else:
                raise ValueError(f"Unsupported file type:{ext} oly .pdf ,.txt, .doc and .docx are supported")

            return loader.load()
        except Exception as e:
            raise RuntimeError(f"Failed to load file:{self.file_path}.Error:{e}")

    def get_clean_content(self,docs:list[Document])-> str:

        full_text=" ".join([doc.page_content for doc in docs])

        lines=[line.strip() for line in full_text.splitlines() if line.strip()]

        clean_text=" ".join(lines)
        clean_text=clean_text.encode("ascii","ignore").decode("utf-8")

        return clean_text
    
    def get_metadata(self,docs:list[Document])->dict:
        if not docs:
            return {}
        
        metadata={
            "socurce":str(self.file_path),
            "num_pages":len(docs),
            "file_type":self.file_path.suffix.lower()
        }
        return metadata
