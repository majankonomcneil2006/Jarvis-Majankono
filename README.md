# MAIS — Malawi Autonomous Intelligence System

A staged JARVIS-inspired starter project. It is **not** a finished or guaranteed movie-equivalent JARVIS.

## Stack
- Laravel 12: authenticated web portal and MySQL application data.
- Django 5.2: Python AI service and SQLite conversation memory.
- llama.cpp: local neural-network inference with GGUF models. No Ollama and no paid AI API.
- Separate permission-controlled local agent foundation.
- Original dark HUD-style dashboard.

The owner's test computer (Windows 10, 8 GB RAM, 2nd-generation Intel i3, integrated graphics) is suitable for developing the architecture, but capable local model inference may be slow. No model weights are included.

## Start
1. Read `documentation/IMPLEMENTATION_GUIDE.md`.
2. Read `documentation/EXISTING_ZIP_REVIEW.md`.
3. Set up Django using `django_ai/README.md`.
4. Create Laravel using `laravel_portal/README.md`, then copy its integration files.
5. Follow `documentation/ROADMAP.md`.

Django and llama.cpp bind to loopback for local development. Never expose the Django service, inference server or local agent directly to the public internet.
