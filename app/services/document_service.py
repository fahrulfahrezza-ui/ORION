from app.pipeline.document_pipeline import DocumentPipeline


def ingest_document(file_path: str):

    return DocumentPipeline.ingest(file_path)