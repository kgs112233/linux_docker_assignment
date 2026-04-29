from django.urls import path
from game import views

urlpatterns = [
    path('', views.lobby, name='lobby'),              # 게임 목록 (로비)
    path('minesweeper/', views.minesweeper, name='minesweeper'), # 지뢰찾기 게임 페이지
    path('save_score/', views.save_score, name='save_score'),
]
