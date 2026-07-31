from app.pipeline.document_pipeline import DocumentPipeline

jumlah = DocumentPipeline.ingest(
    "sample_files/document.pdf"
)

print(jumlah)