from django.db import transaction

from .models import Chunk, MediaItem

_model = None


def get_model():
    """Load the embedding model once and reuse it."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def chunk_text(text, chunk_size=120, overlap=20):
    """Split text into overlapping chunks of about `chunk_size` words."""
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    words = text.split()
    if not words:
        return []

    chunks = []
    step = chunk_size - overlap
    start = 0
    while start < len(words):
        chunks.append(" ".join(words[start:start + chunk_size]))
        if start + chunk_size >= len(words):
            break
        start += step
    return chunks


def index_text_item(item):
    """Read a text MediaItem, chunk it, embed the chunks and store them."""
    item.status = MediaItem.Status.PROCESSING
    item.save(update_fields=["status", "updated_at"])

    try:
        with item.file.open("rb") as f:
            text = f.read().decode("utf-8")

        chunks = chunk_text(text)
        if not chunks:
            raise ValueError("No text found in file")

        embeddings = get_model().encode(chunks, normalize_embeddings=True)

        with transaction.atomic():
            item.chunks.all().delete()
            Chunk.objects.bulk_create([
                Chunk(media_item=item, chunk_index=i, text=t, embedding=e.tolist())
                for i, (t, e) in enumerate(zip(chunks, embeddings))
            ])
            item.status = MediaItem.Status.INDEXED
            item.save(update_fields=["status", "updated_at"])

    except Exception:
        item.status = MediaItem.Status.FAILED
        item.save(update_fields=["status", "updated_at"])
        raise

    return len(chunks)