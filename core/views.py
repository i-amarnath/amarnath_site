# core/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.conf import settings
from .models import Post, Venture, Experience
from .forms import PostForm

def home(request):
    posts = Post.objects.filter(published=True).order_by("-created_at")[:3]
    ventures = Venture.objects.all()
    experiences = Experience.objects.all().order_by("-order")
    return render(request, "home.html", {"posts": posts, "ventures": ventures, "experiences": experiences})

def blog_list(request):
    posts = Post.objects.filter(published=True).order_by("-created_at")
    return render(request, "blog_list.html", {"posts": posts})

def blog_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog_detail.html", {"post": post})

def ventures(request):
    ventures = Venture.objects.all()
    return render(request, "ventures.html", {"ventures": ventures})

def experience(request):
    experiences = Experience.objects.all().order_by("-order")
    return render(request, "experience.html", {"experiences": experiences})

def contact(request):
    return render(request, "contact.html")

# Custom lightweight admin login/dashboard
def admin_amarnath_login(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if username == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD:
            request.session["amarnath_admin"] = True
            return redirect("admin_amarnath_dashboard")
        error = "Invalid credentials"
    return render(request, "admin_login.html", {"error": error})

def admin_amarnath_dashboard(request):
    if not request.session.get("amarnath_admin"):
        return redirect("admin_amarnath")
    posts = Post.objects.all().order_by("-created_at")
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect(post.get_absolute_url())
    return render(request, "admin_dashboard.html", {"posts": posts, "form": form})

def admin_amarnath_logout(request):
    request.session.flush()
    return redirect("admin_amarnath")
