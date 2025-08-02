#!/bin/bash

echo "🚀 Iniciando Gerador de Código com IA Amazon..."

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8+"
    exit 1
fi

# Verificar se pip está instalado
if ! command -v pip &> /dev/null; then
    echo "❌ pip não encontrado. Por favor, instale pip"
    exit 1
fi

# Instalar dependências se necessário
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

echo "📥 Instalando dependências..."
pip install -r requirements.txt

# Verificar se o arquivo .env existe
if [ ! -f ".env" ]; then
    echo "⚠️  Arquivo .env não encontrado!"
    echo "Por favor, configure suas credenciais AWS no arquivo .env"
    echo "Exemplo:"
    echo "AWS_REGION=us-east-1"
    echo "AWS_ACCESS_KEY_ID=sua_access_key"
    echo "AWS_SECRET_ACCESS_KEY=sua_secret_key"
    exit 1
fi

echo "🌟 Iniciando aplicação..."
echo "📱 Acesse: http://localhost:5000"
echo "⏹️  Para parar: Ctrl+C"
echo ""

python app.py
