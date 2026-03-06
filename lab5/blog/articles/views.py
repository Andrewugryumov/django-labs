from django.http import Http404
from django.shortcuts import render, redirect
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


def create_post(request):
    if request.user.is_anonymous:
        raise Http404

    if request.method == "POST":
        form = {
            'title': request.POST.get("title", "").strip(),
            'text': request.POST.get("text", "").strip()
        }

        if form["title"] and form["text"]:

            if Article.objects.filter(title=form["title"]).exists():
                form["errors"] = "Статья с таким названием уже существует"
                return render(request, 'create_post.html', {'form': form})

            article = Article.objects.create(
                title=form["title"],
                text=form["text"],
                author=request.user
            )

            return redirect('get_article', article_id=article.id)

        form["errors"] = "Не все поля заполнены"
        return render(request, 'create_post.html', {'form': form})

    return render(request, 'create_post.html', {'form': {}})

