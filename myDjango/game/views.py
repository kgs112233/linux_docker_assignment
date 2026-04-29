import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import GameResult, Game

# --- 1. 로비 화면 ---
def lobby(request):
    # DB에 저장된 '유저 생성 게임' 리스트 가져오기
    dynamic_games = Game.objects.all().order_by('-created_at')
    return render(request, 'game/lobby.html', {'dynamic_games': dynamic_games})

# --- 2. 공식 게임 (파일 기반) ---
def minesweeper(request):
    results = GameResult.objects.order_by('play_time')[:10]
    return render(request, 'game/minesweeper.html', {'results': results})

def number_game(request):
    results = GameResult.objects.order_by('play_time')[:10]
    return render(request, 'game/number_game.html', {'results': results})

# --- 3. 유저 생성 게임 (DB 기반) ---
def play_dynamic_game(request, game_id):
    # DB에서 HTML 코드를 꺼내와서 화면에 뿌려줌
    game = get_object_or_404(Game, pk=game_id)
    return render(request, 'game/play.html', {'game': game})

def add_game(request):
    if request.method == "POST":
        title = request.POST.get('title')
        html_content = request.POST.get('html_content')
        Game.objects.create(title=title, html_content=html_content)
        return redirect('lobby')
    return render(request, 'game/add_game.html')

# --- 4. 점수 저장 API ---
def save_score(request):
    if request.method == "POST":
        data = json.loads(request.body)
        GameResult.objects.create(
            player_name=data.get('player_name', 'Anonymous'),
            play_time=data.get('play_time', 0)
        )
        return JsonResponse({"status": "success"})
    return JsonResponse({"status": "error"})
