
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,)
from drf_spectacular.views import (SpectacularAPIView,SpectacularSwaggerView,SpectacularRedocView,)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('employees.urls')),

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # OpenAPI Schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Swagger UI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # ReDoc
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    
    # versioning
    path('api/<str:version>/', include('employees.urls')),
    # V1 API Documentation
path('api/schema/v1/', SpectacularAPIView.as_view(api_version='v1'), name='schema-v1'),
path('api/docs/v1/', SpectacularSwaggerView.as_view(url_name='schema-v1'), name='swagger-ui-v1'),

# V2 API Documentation
path('api/schema/v2/', SpectacularAPIView.as_view(api_version='v2'), name='schema-v2'),
path('api/docs/v2/', SpectacularSwaggerView.as_view(url_name='schema-v2'), name='swagger-ui-v2'),
]
