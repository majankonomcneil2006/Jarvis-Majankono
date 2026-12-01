from django.contrib import admin
from django.urls import path
from assistant.views import HealthView, ChatView, SystemStatusView
urlpatterns = [path("admin/",admin.site.urls),path("api/health/",HealthView.as_view()),path("api/chat/",ChatView.as_view()),path("api/system/status/",SystemStatusView.as_view())]
