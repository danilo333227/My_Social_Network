from django.urls import path
from .views import home,toggle_post_like, toggle_comment_like,create_post, profile_view

urlpatterns = [
    path('', home, name='home'),
    path('create/', create_post, name='create-post'),
    path('like/post/<int:post_id>/', toggle_post_like, name='post-like'),
    path('like/comment/<int:comment_id>/', toggle_comment_like, name='comment-like'),
    path('profile/<str:username>/', profile_view, name='profile')
]