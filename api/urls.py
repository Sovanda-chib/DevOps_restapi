from django.urls import path
from . import views

# urlpatterns = [
#     path('hello/', views.hello),
#     path('create_student/',views.create_student ),
#     path('get_all_students', views.get_all_students),
#     path('get_single/<int:id>', views.get_single),
#     path('update_student/<int:id>', views.update_student),
#     path('delete_student/<int:id>', views.delete_student),
    
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     # API
#     path('api/students/', views.student_list_create),
#     path('api/students/<int:pk>/', views.student_detail),

#     # Templates
#     path('list/', views.student_list_page, name='student_list_page'),
#     path('create/', views.student_create_page),
#     path('update/<int:pk>/', views.student_update_page),
#     path('delete/<int:pk>/', views.student_delete_page),
# ]



urlpatterns = [

    # ===== TEMPLATE ROUTES (UI) =====
    path('', views.student_list_page, name='student_list_page'),
    path('create/', views.student_create_page, name='student_create'),
    path('update/<int:pk>/', views.student_update_page, name='student_update'),
    path('delete/<int:pk>/', views.student_delete_page, name='student_delete'),

    # ===== REST API ROUTES =====
    path('api/students/', views.student_list_create),
    path('api/students/<int:pk>/', views.student_detail),
]