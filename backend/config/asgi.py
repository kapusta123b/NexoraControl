import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

django_asgi_app = get_asgi_application()

from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path

from apps.agents.consumer import MonitoringConsumer

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    
    "websocket": AuthMiddlewareStack(
        URLRouter([
            path("ws/monitor/<int:agent_id>/", MonitoringConsumer.as_asgi()),
        ])
    ),
})
