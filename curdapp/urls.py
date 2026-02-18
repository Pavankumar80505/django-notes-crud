from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('',views.curd,name='curd'),
    path('addnote/',views.addnote,name='addnote'),
    path('delet/ <int:pk>/',views.delet,name='delet'),
    path('upd/ <int:pk>/',views.upd,name='upd'),
]

urlpatterns +=static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)