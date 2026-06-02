from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Post, Comment, Profile, Notification

def get_unread_count(user):
    if user.is_authenticated:
        return Notification.objects.filter(recipient=user, is_read=False).count()
    return 0

@login_required
def feed(request):
    following_users = Profile.objects.filter(followers=request.user).values_list('user', flat=True)
    posts = Post.objects.filter(author__in=list(following_users) + [request.user.id])
    if not posts.exists():
        posts = Post.objects.all()
    suggested_users = User.objects.exclude(id=request.user.id).exclude(
        id__in=Profile.objects.filter(followers=request.user).values_list('user', flat=True)
    )[:5]
    return render(request, 'core/feed.html', {
        'posts': posts,
        'suggested_users': suggested_users,
        'unread_notifications_count': get_unread_count(request.user),
    })

@login_required
def create_post(request):
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        image = request.FILES.get('image')
        if content or image:
            Post.objects.create(author=request.user, content=content, image=image)
            messages.success(request, 'Post created!')
    return redirect('feed')

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    messages.success(request, 'Post deleted.')
    return redirect('feed')

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
        if post.author != request.user:
            Notification.objects.get_or_create(
                recipient=post.author, sender=request.user,
                notif_type='like', post=post
            )
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'liked': liked, 'count': post.likes_count()})
    return redirect('feed')

@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            Comment.objects.create(post=post, author=request.user, content=content)
            if post.author != request.user:
                Notification.objects.create(
                    recipient=post.author, sender=request.user,
                    notif_type='comment', post=post
                )
    return redirect('post_detail', post_id=post_id)

@login_required
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all()
    return render(request, 'core/post_detail.html', {
        'post': post, 'comments': comments,
        'unread_notifications_count': get_unread_count(request.user),
    })

def user_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=profile_user)
    posts = Post.objects.filter(author=profile_user)
    is_following = request.user.is_authenticated and profile.followers.filter(id=request.user.id).exists()
    return render(request, 'core/profile.html', {
        'profile_user': profile_user, 'profile': profile,
        'posts': posts, 'is_following': is_following,
        'unread_notifications_count': get_unread_count(request.user),
    })

@login_required
def follow_user(request, username):
    target_user = get_object_or_404(User, username=username)
    if target_user == request.user:
        messages.warning(request, "You can't follow yourself.")
        return redirect('user_profile', username=username)
    profile, _ = Profile.objects.get_or_create(user=target_user)
    if profile.followers.filter(id=request.user.id).exists():
        profile.followers.remove(request.user)
        messages.info(request, 'Unfollowed ' + username + '.')
    else:
        profile.followers.add(request.user)
        Notification.objects.create(
            recipient=target_user, sender=request.user, notif_type='follow'
        )
        messages.success(request, 'Following ' + username + '!')
    return redirect('user_profile', username=username)

def explore(request):
    users = User.objects.exclude(id=request.user.id) if request.user.is_authenticated else User.objects.all()
    users = users[:20]
    recent_posts = Post.objects.all()[:20]
    return render(request, 'core/explore.html', {
        'users': users, 'recent_posts': recent_posts,
        'unread_notifications_count': get_unread_count(request.user),
    })

def search(request):
    query = request.GET.get('q', '').strip()
    users = []
    posts = []
    if query:
        users = User.objects.filter(Q(username__icontains=query) | Q(first_name__icontains=query))
        posts = Post.objects.filter(content__icontains=query)
    return render(request, 'core/search.html', {
        'query': query, 'users': users, 'posts': posts,
        'unread_notifications_count': get_unread_count(request.user),
    })

@login_required
def notifications(request):
    notifs = Notification.objects.filter(recipient=request.user)
    notifs.update(is_read=True)
    return render(request, 'core/notifications.html', {
        'notifications': notifs,
        'unread_notifications_count': 0,
    })
