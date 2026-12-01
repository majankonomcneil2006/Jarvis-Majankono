from django.test import TestCase, override_settings
from .models import Conversation, Message
class MaisApiTests(TestCase):
    def test_health(self):
        r=self.client.get("/api/health/")
        self.assertEqual(r.status_code,200)
        self.assertEqual(r.json()["status"],"online")
    def test_status(self):
        self.assertEqual(self.client.get("/api/system/status/").status_code,200)
    @override_settings(MAIS_INTERNAL_API_TOKEN="test-secret")
    def test_chat_requires_token(self):
        r=self.client.post("/api/chat/",{"message":"hello"},content_type="application/json")
        self.assertEqual(r.status_code,403)
    def test_memory_models(self):
        c=Conversation.objects.create(title="test")
        Message.objects.create(conversation=c,role="user",content="hello")
        self.assertEqual(c.messages.count(),1)
