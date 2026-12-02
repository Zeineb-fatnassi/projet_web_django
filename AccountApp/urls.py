from django.urls import path
from .views import home


urlpatterns = [
    path('home/<str:name>', home, name='homePage'),
    #path('specialities/', ListSpecialities, name='listSpecialities'),
    path('specialities/', ListSpecialitiesView.as_view(), name='listSpecialities'),
    path('specialities/<int:id>', detailSpeciality, name='detailSpeciality'),
    path('specialities/create',AddSpecialityView.as_view(), name='createSpeciality')


]