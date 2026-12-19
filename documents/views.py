from django.shortcuts import render
from .models import Document


def unoptimized_demo(request):
    documents = Document.objects.all()[:100]

    return render(
        request,
        "documents/optimization_demo.html",
        {
            "documents": documents,
            "page_title": "Unoptimized Document Queries",
        },
    )


def optimized_demo(request):
    documents = Document.objects.select_related(
        "author",
        "category"
    ).prefetch_related(
        "tags"
    )[:100]

    return render(
        request,
        "documents/optimization_demo.html",
        {
            "documents": documents,
            "page_title": "Optimized Document Queries",
        },
    )