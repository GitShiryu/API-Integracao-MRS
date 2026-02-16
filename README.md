# 🔌 MRS Logística - API de Integração Operacional

![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python)
![Swagger](https://img.shields.io/badge/Swagger-Docs-85EA2D?style=for-the-badge&logo=swagger)

> **Middleware desenvolvido para orquestrar a comunicação entre o sistema de Visão Computacional e o Dashboard Gerencial, simulando integração com ERP (SAP).**

![Documentação Automática](docs_preview.jpeg)

## 🎯 Objetivo do Projeto
Em grandes operações logísticas, sistemas isolados não geram valor. Este projeto atua como o **cérebro central** que:
1.  **Recebe** alertas de segurança em tempo real via REST API (vindos das câmeras com IA).
2.  **Processa** regras de negócio (ex: incidente CRÍTICO abre chamado automático).
3.  **Simula** a integração com o legado (SAP) para abertura de ordens de manutenção.
4.  **Serve** dados consolidados para o Dashboard de gestão.

## 🚀 Arquitetura da Solução
* **Framework:** FastAPI (Alta performance e assíncrono).
* **Documentação:** Swagger UI / OpenAPI (Gerada automaticamente).
* **Endpoints:**
    * `POST /v1/registrar_incidente`: Recebe JSON da câmera.
    * `GET /v1/status_patio`: Fornece métricas para o Dashboard.

## 💻 Como Rodar Localmente
Execute os comandos no terminal:

```bash
# 1. Instalar dependências
pip install fastapi uvicorn

# 2. Iniciar o servidor
uvicorn main:app --reload

Após iniciar, acesse a documentação interativa em: http://localhost:8000/docs

Desenvolvido por Rômulo | Foco em Integração de Sistemas e Backend Moderno.
