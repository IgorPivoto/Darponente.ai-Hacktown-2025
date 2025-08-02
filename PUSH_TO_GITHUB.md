# 🚀 Como fazer push do Darponent.ai para o GitHub

## 📋 Status Atual
- ✅ Repositório local criado e configurado
- ✅ Remote origin adicionado: https://github.com/IgorPivoto/Darponente.ai-Hacktown-2025.git
- ✅ Todos os arquivos commitados
- ⏳ Aguardando autenticação para push

## 🔐 Opção 1: Usar Token de Acesso Pessoal (Recomendado)

### Passo 1: Criar Token no GitHub
1. Acesse: https://github.com/settings/tokens
2. Clique em "Generate new token" > "Generate new token (classic)"
3. **Note**: `Darponent.ai Hackathon 2025`
4. **Expiration**: 30 days (ou conforme necessário)
5. **Scopes**: Marque `repo` (Full control of private repositories)
6. Clique em "Generate token"
7. **COPIE O TOKEN** (você não verá novamente!)

### Passo 2: Fazer Push com Token
```bash
cd /mnt/c/Users/igorp/ai-code-generator

# Fazer push usando o token como senha
git push -u origin main
# Quando pedir:
# Username: IgorPivoto
# Password: [COLE_SEU_TOKEN_AQUI]
```

## 🔐 Opção 2: Configurar SSH (Alternativa)

### Passo 1: Gerar Chave SSH
```bash
ssh-keygen -t ed25519 -C "silvapivotoigor@gmail.com"
# Pressione Enter para aceitar o local padrão
# Digite uma senha (opcional)
```

### Passo 2: Adicionar Chave ao SSH Agent
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

### Passo 3: Copiar Chave Pública
```bash
cat ~/.ssh/id_ed25519.pub
# Copie toda a saída
```

### Passo 4: Adicionar no GitHub
1. Acesse: https://github.com/settings/keys
2. Clique em "New SSH key"
3. **Title**: `Darponent.ai Development`
4. **Key**: Cole a chave pública
5. Clique em "Add SSH key"

### Passo 5: Alterar Remote para SSH
```bash
cd /mnt/c/Users/igorp/ai-code-generator
git remote set-url origin git@github.com:IgorPivoto/Darponente.ai-Hacktown-2025.git
git push -u origin main
```

## 🎯 Opção 3: Push Manual (Mais Simples)

Se as opções acima não funcionarem, você pode:

1. **Baixar os arquivos localmente**:
   - Copie todos os arquivos da pasta `/mnt/c/Users/igorp/ai-code-generator/`
   - Exceto as pastas `.git` e `venv`

2. **Upload manual no GitHub**:
   - Acesse: https://github.com/IgorPivoto/Darponente.ai-Hacktown-2025
   - Clique em "uploading an existing file"
   - Arraste todos os arquivos
   - Commit message: `🏆 Initial upload - Darponent.ai Hackathon 2025`

## 📁 Arquivos para Upload (se usar opção manual)

```
✅ Arquivos principais:
- app.py
- requirements.txt
- .env.example
- .gitignore

✅ Templates e Static:
- templates/index.html
- static/style.css
- static/script.js

✅ Documentação:
- README.md
- AMAZON_Q_DEVELOPER.md
- GITHUB_SETUP.md
- ROADMAP.md
- CONFIGURAR_AWS.md
- aws-setup-guide.md

✅ Testes:
- test_darponent.py
- test_bedrock.py

✅ Scripts:
- run.sh

❌ NÃO incluir:
- .env (contém credenciais)
- venv/ (ambiente virtual)
- .git/ (se fizer upload manual)
- __pycache__/
```

## 🎉 Após o Push

Quando conseguir fazer o push, o repositório terá:

- ✅ **Código completo** do Darponent.ai
- ✅ **Documentação profissional**
- ✅ **Histórico de commits** organizado
- ✅ **Especialização Flutter/Dart**
- ✅ **Branding Hackathon 2025**

## 🏆 Próximos Passos no GitHub

1. **Adicionar Topics**:
   - hackathon-2025
   - darponent-ai
   - flutter
   - dart
   - amazon-bedrock
   - amazon-q-developer

2. **Criar Release v1.0.0**

3. **Adicionar screenshots** da interface

4. **Configurar GitHub Pages** (opcional)

---

**Escolha a opção que preferir e vamos colocar o Darponent.ai no ar! 🚀**
