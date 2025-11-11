from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, "pages/home.html")


def movies(request):
    movies = ["Doom", "Transformers", "Star Wars"]
    context = {"movies": movies}
    return render(request, "pages/movies.html", context)
