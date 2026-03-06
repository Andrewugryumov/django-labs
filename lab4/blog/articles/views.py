from django.http import Http404
from django.shortcuts import render
from .models import Article


def archive(request):
    articles = Article.objects.all()
    return render(request, 'archive.html', {"articles": articles})


def get_article(request, article_id):
    try:
        article = Article.objects.get(id=article_id)
    except Article.DoesNotExist:
        raise Http404

    return render(request, 'article.html', {"article": article})
