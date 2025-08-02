#!/bin/bash

echo "🚀 Darponent.ai - Preparando arquivos para upload manual"
echo "=================================================="

# Criar diretório para arquivos limpos
mkdir -p darponent_upload
cd darponent_upload

# Copiar arquivos essenciais
echo "📁 Copiando arquivos..."

# Código principal
cp ../app.py .
cp ../requirements.txt .
cp ../.env.example .
cp ../.gitignore .
cp ../run.sh .
cp ../app_demo.py .

# Interface
mkdir -p templates static
cp ../templates/index.html templates/
cp ../static/style.css static/
cp ../static/script.js static/

# Documentação
cp ../README.md .
cp ../AMAZON_Q_DEVELOPER.md .
cp ../GITHUB_SETUP.md .
cp ../ROADMAP.md .
cp ../CONFIGURAR_AWS.md .
cp ../aws-setup-guide.md .
cp ../PUSH_TO_GITHUB.md .

# Testes
cp ../test_darponent.py .
cp ../test_bedrock.py .

echo "✅ Arquivos preparados em: darponent_upload/"
echo ""
echo "📋 Arquivos para upload manual:"
ls -la

echo ""
echo "🎯 Próximos passos:"
echo "1. Acesse: https://github.com/IgorPivoto/Darponente.ai-Hacktown-2025"
echo "2. Clique em 'uploading an existing file'"
echo "3. Arraste todos os arquivos desta pasta"
echo "4. Commit message: '🏆 Darponent.ai - Flutter & Dart Code Generator - Hackathon 2025'"
echo ""
echo "🚀 Darponent.ai estará no GitHub!"
