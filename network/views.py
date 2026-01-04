from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import JsonResponse, HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
import json
from django.views.decorators.csrf import csrf_exempt



from .models import User, Post,Follow

@login_required
def index(request):
    if request.method == "POST":
        Post.objects.create(
            user=request.user,
            content=request.POST["content"]
        )
        return HttpResponseRedirect(reverse("index"))
    
    posts = Post.objects.all().order_by("-timestamp")
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, "network/index.html", {
        "page_obj": page_obj
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")

@login_required
def profile(request, username):
    profile_user = User.objects.get(username=username)
    nFollowers = Follow.objects.filter(following=profile_user).count()
    nFollowing = Follow.objects.filter(follower=profile_user).count()
    is_following = Follow.objects.filter(follower=request.user,following=profile_user).exists()
    posts = Post.objects.filter(user=profile_user).order_by("-timestamp")

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    if request.method == "POST" and request.user != profile_user:
        if is_following:
            Follow.objects.filter(follower=request.user, following=profile_user).delete()
        else:
            Follow.objects.create(follower=request.user, following=profile_user)
        return HttpResponseRedirect(reverse("profile", args=[username]))


    return render(request, "network/profile.html", {
        "posts": posts,
        "profile_user": profile_user,
        "nFollowers": nFollowers,
        "nFollowing": nFollowing,
        "is_following": is_following,
        "page_obj": page_obj
    })

@login_required
def following(request):
    following = Follow.objects.filter(follower=request.user).values_list("following", flat=True)
    posts = Post.objects.filter(user__in=following).order_by("-timestamp")

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, "network/following.html", {
        "page_obj": page_obj
    })
def edit(request, id):
    post = Post.objects.get(id=id)

    if request.method == "PUT":
        if post.user == request.user:
            data = json.loads(request.body)
            post.content = data["content"]
            post.save()
            return JsonResponse({"message": "Updated"})
        else:
            return JsonResponse({"error": "Unauthorized"}, status=403)

@csrf_exempt
def like(request, id):
    if request.method == "PUT":
        post = Post.objects.get(id=id)
        if request.user in post.likes.all():
            post.likes.remove(request.user)
            liked = False
        else:
            post.likes.add(request.user)
            liked = True

        return JsonResponse({
            "likes": post.likes.count(),
            "liked": liked
        })