from django.db import models

class GameResult(models.Model):
    player_name = models.CharField(max_length=50) # 플레이어 이름
    play_time = models.IntegerField()             # 플레이 타임 (초)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player_name} - {self.play_time}초"


class Game(models.Model):
    title = models.CharField(max_length=100)
    # 게임의 전체 HTML/CSS/JS 소스코드를 통째로 저장하는 필드
    html_content = models.TextField() 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
