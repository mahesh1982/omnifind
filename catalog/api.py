from rest_framework.decorators import api_view
from rest_framework.response import Response

from .search import search


@api_view(["GET"])
def search_api(request):
    query = request.query_params.get("q", "").strip()
    if not query:
        return Response({"error": "Please provide a question, e.g. ?q=branch hours"}, status=400)

    results = [
        {
            "title": r.media_item.title,
            "media_type": r.media_item.media_type,
            "score": round(1 - r.distance, 3),
            "text": r.text,
            "file_url": r.media_item.file.url,
        }
        for r in search(query, top_k=5)
    ]
    return Response({"query": query, "results": results})