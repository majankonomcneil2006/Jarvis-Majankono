# PROJECT: MAIS — MALAWI AUTONOMOUS INTELLIGENCE SYSTEM

Act as a senior software architect, AI engineer, full-stack developer, applied scientist and security engineer. Build MAIS, an original JARVIS-inspired assistant with a futuristic HUD dashboard, voice, reasoning, knowledge retrieval and safe computer assistance. This is a long-term personal assistant and future Malawi-focused platform. Do not claim fictional or human-level capabilities; implement measurable features and disclose limitations.

## 1. Architecture
- PHP web app: Laravel 12.
- Python AI service: Django 5.2 (Django, not FastAPI).
- Web UI: Laravel Blade, original MAIS HUD styling.
- Desktop: Windows assistant, later phase.
- Main app DB: MySQL through XAMPP.
- AI conversation memory: SQLite managed by Django.
- Local-first, cloud later.
- Local inference: llama.cpp + quantised GGUF model.
- No Ollama; no paid third-party AI APIs.
- Laravel calls Django over private local HTTP. Do not expose Django or llama.cpp publicly.

## 2. Target development computer
Windows 10, XAMPP active, 8 GB RAM, Intel Core i3 2nd generation, integrated graphics. Inspect OS, Python, XAMPP PHP, Composer, Node, MySQL, ports and disk before installing. Do not overwrite working installations. Do not promise large-model performance.

## 3. Directory
Use `C:\MAIS`, outside XAMPP htdocs:
- django_ai/: Django API, orchestration, SQLite memory, model adapter.
- laravel_portal/: Laravel app and dashboard.
- mais_agent/: local agent with permissions.
- desktop_assistant/: desktop UI and future voice.
- shared/, documentation/, models/, backups/.

## 4. Django AI service
Django 5.2 + Django REST Framework:
- GET /api/health/
- POST /api/chat/
- GET /api/system/status/
- SQLite conversations/messages.
- Modular orchestration, memory, security and logging.
- llama.cpp OpenAI-compatible local endpoint, timeouts and honest error reporting.
- Validate input and require an internal shared token for chat.
- Never claim a model is loaded unless verified.

## 5. Neural network
llama.cpp runs a real neural language model using GGUF weights. Application code provides memory, retrieval, task planning, tool validation and permissions; it is not itself a neural network. Verify model publisher, licence, provenance and RAM requirements. Benchmark accuracy, latency and memory. No weights are included.

## 6. Laravel portal
Authentication, overview, chat, system status, model settings, memory, permissions, agent status, audit logs and diagnostics. MySQL via XAMPP. Server-side Laravel HTTP calls to Django; never send internal tokens to browser JavaScript. Use original dark navy, cyan/teal HUD design, animated assistant core, waveform/mic affordance, status cards, activity timeline, responsive layout and visible emergency stop. Do not use copyrighted JARVIS/Marvel logos.

## 7. Local agent
Separate local process, never an unrestricted web-server shell. Use owner-selected folder allowlists, preview before changes, explicit confirmation before overwrites/deletes, hardware/storage/network status, documented owner-authorised device interfaces, audit log, revocable permissions and emergency stop. No credential harvesting, hidden surveillance, interception of private communications, access-control bypass, unauthorised network scanning or silent remote control. Never run AI-generated shell commands automatically.

## 8. Science and engineering
Use requirements and acceptance criteria, versioned models/prompts/datasets, data provenance and licences, representative consented datasets, factuality and hallucination evaluation, latency/memory/task-success measurements, tests, reproducible configuration, logs and security reviews. Malawi knowledge retrieval should preserve source references. Do not present outputs as professional medical/legal/financial advice.

## 9. Eight-phase roadmap
1. Foundation/infrastructure: Python environment, Django, Laravel, local inference engine, model tests, architecture, SQLite and MySQL. Milestone: dashboard reaches Django; health works.
2. Intelligence engine: conversation processing, planning, memory, document understanding, retrieval and model selection.
3. Voice: microphone, speech recognition, wake word, speech output, English/Chichewa testing.
4. Computer integration: approved file management, app launching, browser automation, development assistant, permissions/confirmation.
5. Malawi knowledge: reliable public information, Chichewa dataset, document retrieval, local knowledge base, factuality evaluation.
6. Specialised modules: agriculture, education, business, public services, healthcare administration.
7. Multi-device: desktop, Android, secure local network, approved hardware.
8. Testing/deployment: performance, security, model evaluation, user testing, documentation and pilot.

## 10. Method
Work in small tested stages. Inspect before modifying. Explain commands and exact paths. Do not delete/overwrite without approval. Do not expose local services publicly. Diagnose errors honestly. Deliver a ZIP only after code checks and limitations are documented.
