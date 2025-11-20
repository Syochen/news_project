from django.urls import path
from .views import NewsListView, NewsDetailView, NewsCreateView
from .views import ContactView
from . import views
from .views import NewsUpdateView, NewsDeleteView

app_name = 'newsapp'

urlpatterns = [
    path('', NewsListView.as_view(), name='index'),  # 一覧（全カテゴリ）
    path('news/create/', NewsCreateView.as_view(), name='news_create'),  # 投稿
    path('news/<int:pk>/', NewsDetailView.as_view(), name='news_detail'),  # 詳細
    path('category/<str:name>/', NewsListView.as_view(), name='category_news'),  # カテゴリ別一覧
    path('contact/', ContactView.as_view(), name='contact'),
    path('mypage/', views.MyPageView.as_view(), name='mypage'),
    path('news/<int:pk>/edit/', NewsUpdateView.as_view(), name='news_edit'),
    path('news/<int:pk>/delete/', NewsDeleteView.as_view(), name='news_delete'),
]
