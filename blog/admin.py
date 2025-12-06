from django.contrib import admin
from .models import Posts,blogcomment,blogreplies

admin.site.register(Posts)
admin.site.register(blogcomment)
admin.site.register(blogreplies)