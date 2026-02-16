from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
import random

# --- CONFIGURAÇÃO DA API (Simulação de Backend Corporativo) ---
app = FastAPI(
    title="MRS Logística - API de Integração Operacional",
    description="Middleware para conexão entre Visão Computacional, Dashboard e SAP.",
    version="1.0.0"
)

# Modelo de Dados (O que a API espera receber da IA)
class AlertaSeguranca(BaseModel):
    camera_id: str
    nivel_risco: str  # "CRITICO", "ALERTA", "NORMAL"
    localizacao: str
    timestamp: str

# Banco de dados em memória (Simula o banco real)
historico_alertas = []

@app.get("/")
def home():
    """Rota de verificação de saúde do sistema (Health Check)"""
    return {
        "sistema": "MRS Middleware API",
        "status": "Online",
        "versao": "1.0.0",
        "ambiente": "Produção (Simulado)"
    }

# 1. Endpoint que RECEBE o alerta da IA (Visão Computacional manda pra cá)
@app.post("/v1/registrar_incidente")
def registrar_alerta(alerta: AlertaSeguranca):
    # Simulação de Lógica de Negócio (Enterprise Logic)
    
    # Se for CRÍTICO, simula abertura de chamado no SAP
    chamado_sap = None
    if alerta.nivel_risco == "CRITICO":
        chamado_sap = f"SAP-{random.randint(10000, 99999)}"
        print(f"⚠️ [SAP INTEGRATION] Chamado de Manutenção de Via aberto: {chamado_sap}")
    
    # Salva no histórico
    dados_processados = {
        "dados_originais": alerta,
        "chamado_sap": chamado_sap,
        "recebido_em": datetime.now().isoformat()
    }
    historico_alertas.append(dados_processados)
    
    return {
        "mensagem": "Incidente processado com sucesso",
        "protocolo": random.randint(1000, 9999),
        "integracao_sap": "OK" if chamado_sap else "N/A"
    }

# 2. Endpoint que ENTREGA os dados para o Dashboard (Frontend consome daqui)
@app.get("/v1/status_patio")
def pegar_status():
    qtd_criticos = sum(1 for a in historico_alertas if a["dados_originais"].nivel_risco == "CRITICO")
    
    return {
        "total_incidentes_hoje": len(historico_alertas),
        "incidentes_criticos": qtd_criticos,
        "ultimos_alertas": historico_alertas[-5:], # Retorna os 5 mais recentes
        "status_operacional": "RESTRIÇÃO" if qtd_criticos > 0 else "NORMAL"
    }