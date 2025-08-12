from rest_framework import routers
from .views import PostViewSet, CommentViewSet, CategoryViewSet, ProfileViewSet

router = routers.DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'comments', CommentViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'profiles', ProfileViewSet)

urlpatterns = router.urls
