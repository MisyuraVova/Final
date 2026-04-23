from django.db import models

class UserProfile(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.username


class Game(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    release_year = models.IntegerField()

    def __str__(self):
        return self.title


class Progress(models.Model):
    user_name = models.CharField(max_length=50)
    game_title = models.CharField(max_length=100)
    progress_percent = models.IntegerField()

    def __str__(self):
        return f"{self.user_name} - {self.game_title} ({self.progress_percent}%)"


class Achievement(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    points = models.IntegerField()

    def __str__(self):
        return self.title


class Session(models.Model):
    user_name = models.CharField(max_length=50)
    game_title = models.CharField(max_length=100)
    hours_played = models.FloatField()

    def __str__(self):
        return f"{self.user_name} played {self.game_title}"


class Review(models.Model):
    user_name = models.CharField(max_length=50)
    game_title = models.CharField(max_length=100)
    rating = models.IntegerField()
    comment = models.TextField()

    def __str__(self):
        return f"{self.user_name} - {self.rating}"
