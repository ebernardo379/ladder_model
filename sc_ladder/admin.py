from django.contrib import admin
from .models import scUser
from .models import scUserData, scUserRaceData

# Register your models here.
admin.site.register(scUser)
admin.site.register(scUserData)
admin.site.register(scUserRaceData)
