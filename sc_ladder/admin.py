from django.contrib import admin
from .models import scUser
from .models import scUserData

# Register your models here.
admin.site.register(scUser)
admin.site.register(scUserData)
