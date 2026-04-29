from django.contrib import admin
from django.urls import path
from game import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.lobby, name='lobby'),
    
    # 공식 게임 경로 (지뢰찾기, 숫자게임)
    path('minesweeper/', views.minesweeper, name='minesweeper'),
    path('number_game/', views.number_game, name='number_game'),
    
    # 유저 생성 게임 경로 (+버튼으로 추가한 게임)
    path('play/<int:game_id>/', views.play_dynamic_game, name='play_dynamic_game'),
    path('add_game/', views.add_game, name='add_game'),
    
    # 점수 저장 API
    path('save_score/', views.save_score, name='save_score'),
]
