from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Comment,Post, PostLike,Comment, CommentLike
from .forms import CommentForm
from django.contrib.auth.models import User

def home(request):

    posts = Post.objects.all().order_by('-created_at')

    if request.method == 'POST':

        if request.user.is_authenticated:

            post_id = request.POST.get('post_id')

            post = get_object_or_404(Post, id=post_id)

            form = CommentForm(request.POST)

            if form.is_valid():

                comment = form.save(commit=False)

                comment.author = request.user
                comment.post = post

                comment.save()

        return redirect('home')

    form = CommentForm()

    return render(request, 'home.html', {
        'posts': posts,
        'form': form
    })

def toggle_post_like(request, post_id):

    if not request.user.is_authenticated:
        return redirect('login')

    post = get_object_or_404(Post, id=post_id)

    like = PostLike.objects.filter(user=request.user, post=post)

    if like.exists():
        like.delete()
    else:
        PostLike.objects.create(user=request.user, post=post)

    return redirect(request.META.get('HTTP_REFERER'))

def toggle_comment_like(request, comment_id):

    if not request.user.is_authenticated:
        return redirect('login')

    comment = get_object_or_404(Comment, id=comment_id)

    like = CommentLike.objects.filter(user=request.user, comment=comment)

    if like.exists():
        like.delete()
    else:
        CommentLike.objects.create(user=request.user, comment=comment)

    return redirect(request.META.get('HTTP_REFERER'))

@login_required
def create_post(request):

    if request.method == 'POST':

        content = request.POST.get('content')

        if content:
            Post.objects.create(
                author=request.user,
                content=content
            )

        return redirect('home')

    return render(request, 'create_post.html')

def profile_view(request, username):

    profile_user = get_object_or_404(
        User,
        username=username
    )

    posts = Post.objects.filter(
        author=profile_user
    ).order_by('-created_at')

    if request.method == 'POST':

        if request.user.is_authenticated:

            post_id = request.POST.get('post_id')

            post = get_object_or_404(Post, id=post_id)

            form = CommentForm(request.POST)

            if form.is_valid():

                comment = form.save(commit=False)

                comment.author = request.user
                comment.post = post

                comment.save()

        return redirect(
            'profile',
            username=username
        )

    form = CommentForm()

    return render(request, 'profile.html', {
        'profile_user': profile_user,
        'posts': posts,
        'form': form
    })