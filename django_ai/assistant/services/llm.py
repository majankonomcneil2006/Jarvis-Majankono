import requests
from django.conf import settings
class ModelUnavailable(Exception):
    pass
def generate_reply(messages):
    url=f"{settings.LLAMA_CPP_BASE_URL}/chat/completions"
    payload={"model":settings.LLAMA_CPP_MODEL,"messages":messages,"temperature":0.5,"max_tokens":512,"stream":False}
    try:
        response=requests.post(url,json=payload,timeout=settings.LLAMA_CPP_TIMEOUT)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except (requests.RequestException,KeyError,IndexError,ValueError) as exc:
        raise ModelUnavailable("Local language model unavailable. Start llama.cpp and verify its URL and model configuration.") from exc
