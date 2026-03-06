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

def login_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("archive")

        else:
            return render(request, "users/login.html", {
                "error": "Неверный логин или пароль"
            })

    return render(request, "users/login.html")

def logout_user(request):
    logout(request)
    return redirect("archive")

def register_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if username and email and password:

            if User.objects.filter(username=username).exists():
                return render(request, "users/register.html", {
                    "error": "Пользователь с таким именем уже существует"
                })

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            login(request, user)

            return redirect("archive")

        else:
            return render(request, "users/register.html", {
                "error": "Не все поля заполнены"
            })

    return render(request, "users/register.html")
