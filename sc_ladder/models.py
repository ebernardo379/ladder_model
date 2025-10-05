from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager 
from django.utils import timezone
# Create your models here.
class scUserManager(BaseUserManager):
    def create_user(self, email, username, password=None):
        if not email:
            raise ValueError("Unique email is required.")
        if not username:
            raise ValueError("Unique username is required.")
        
        user = self.model(
                    email=self.normalize_email(email),
                    username=username,
                )
        
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password):
        user = self.create_user(
                    email=self.normalize_email(email),
                    password=password,
                    username=username,
                )
        user.is_admin = True
        user.is_staff = True
        user.save(using=self._db)
        return user

class scUser(AbstractBaseUser):
    username = models.CharField(max_length=32, unique=True)
    email = models.EmailField(max_length=256, unique=True, verbose_name='email')
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ["username"]

    objects = scUserManager()

    def __str__(self):
        return self.username
    
    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return True

class scUserData(models.Model):
    user_id = models.ForeignKey(scUser, on_delete=models.DO_NOTHING)
    #profile_pic = models.
    bio = models.CharField(max_length=444)
    
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    avg_elo = models.IntegerField(default=1000)

    def __str__(self):
        return self.user_id.username

class scUserRaceData(models.Model):
    user_id = models.ForeignKey(scUserData, on_delete=models.DO_NOTHING)
    race = models.CharField(max_length=10)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    elo = models.IntegerField(default=1000)

    def __str__(self):
        return self.user_id.user_id.username + "_" + self.race

class Matches(models.Model):
    player1_id = models.ForeignKey(scUserData, on_delete=models.DO_NOTHING, related_name='player1')
    player2_id = models.ForeignKey(scUserData, on_delete=models.DO_NOTHING, related_name='player2')
    player1_race = models.CharField(max_length=10) # Maybe need CHOICES field 
    player2_race = models.CharField(max_length=10)
    winner = models.BooleanField(default=True) # True = player 1 wins, false = player 2 wins
    date_time = models.DateTimeField(default=timezone.now)

    map_played = models.CharField(max_length=44) # can be blank
    time_played = models.IntegerField(default=0) #
    replay = models.CharField(max_length=64) #

class Pending_Matches(models.Model): 
    player1_id = models.ForeignKey(scUserData, on_delete=models.DO_NOTHING, related_name='pending1')
    player2_id = models.ForeignKey(scUserData, on_delete=models.DO_NOTHING, related_name='pending2')
    player1_race = models.CharField(max_length=10) # Maybe need CHOICES field 
    player2_race = models.CharField(max_length=10)
    winner = models.BooleanField(default=True) # True = player 1 wins, false = player 2 wins
    date_time = models.DateTimeField(default=timezone.now)
    
    status = models.BooleanField(default=True) # True = pending, false = declined, NULL/Deleted when accepted (copied to Matches db)

    extra_map = models.CharField(max_length=44) # can be blank
    extra_time = models.IntegerField(default=0) #
    extra_replay = models.CharField(max_length=64) #
