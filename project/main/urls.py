from django.urls import path
from .views import index, phone_by_category, detail, save_comment, update_comment, delete_comment

urlpatterns = [
    path("", index, name="home"),
    path("category/<int:category_id>/", phone_by_category, name="phone_by_category"),
    path('phone/<int:phone_id>/', detail, name='detail'),
    path('add/comment/<int:phone_id>/', save_comment, name='save_comment'),
    path('update/comment/<int:comment_id>/', update_comment, name='update_comment'),
    path('delete/comment/<int:comment_id>/', delete_comment, name='delete_comment'),
]
