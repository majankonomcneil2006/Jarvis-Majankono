import requests
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, serializers
from rest_framework.permissions import AllowAny
from .models import Conversation, Message
from .security import InternalServiceTokenPermission
from .services.llm import generate_reply, ModelUnavailable
from .services.system_info import get_system_status
class ChatInputSerializer(serializers.Serializer):
    message=serializers.CharField(max_length=12000,allow_blank=False)
    conversation_id=serializers.IntegerField(required=False,min_value=1)
class HealthView(APIView):
    permission_classes=[AllowAny]
    def get(self,request):
        reachable=False
        try: reachable=requests.get(f"{settings.LLAMA_CPP_BASE_URL}/models",timeout=2).ok
        except requests.RequestException: pass
        return Response({"service":"MAIS Django AI","status":"online","model_server_reachable":reachable,"model":settings.LLAMA_CPP_MODEL})
class SystemStatusView(APIView):
    permission_classes=[AllowAny]
    def get(self,request):
        try: return Response({"service":"online","system":get_system_status()})
        except Exception: return Response({"service":"online","system":{"status":"metrics_unavailable"}})
class ChatView(APIView):
    permission_classes=[InternalServiceTokenPermission]
    def post(self,request):
        serializer=ChatInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        text=serializer.validated_data["message"].strip()
        cid=serializer.validated_data.get("conversation_id")
        conversation=Conversation.objects.filter(pk=cid).first() if cid else Conversation.objects.create(title=text[:80])
        if conversation is None: return Response({"error":"Conversation not found."},status=404)
        recent=list(conversation.messages.order_by("-created_at")[:12]); recent.reverse()
        messages=[{"role":"system","content":"You are MAIS, a helpful assistant. Be accurate, state uncertainty, and ask before external actions."}]
        messages.extend({"role":m.role,"content":m.content} for m in recent)
        messages.append({"role":"user","content":text})
        Message.objects.create(conversation=conversation,role="user",content=text)
        try: answer=generate_reply(messages)
        except ModelUnavailable as exc:
            return Response({"error":str(exc),"conversation_id":conversation.id,"model_available":False},status=status.HTTP_503_SERVICE_UNAVAILABLE)
        Message.objects.create(conversation=conversation,role="assistant",content=answer)
        return Response({"success":True,"conversation_id":conversation.id,"response":answer,"model":settings.LLAMA_CPP_MODEL})
