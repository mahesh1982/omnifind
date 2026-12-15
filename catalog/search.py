from pgvector.django import CosineDistance

from .indexing import get_model
from .models import Chunk, MediaItem


def search(query, top_k=5):
    """Return the chunks whose meaning is closest to the query."""
    query_embedding = get_model().encode(query, normalize_embeddings=True).tolist()

    return (
        Chunk.objects
        .filter(media_item__status=MediaItem.Status.INDEXED)
        .select_related("media_item")
        .annotate(distance=CosineDistance("embedding", query_embedding))
        .order_by("distance")[:top_k]
    )