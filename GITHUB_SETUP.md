# 🚀 Como criar o repositório no GitHub

## Passo 1: Criar repositório no GitHub

1. Acesse: https://github.com/new
2. **Repository name**: `ai-code-generator-hackathon-2025`
3. **Description**: `🏆 AI Code Generator built for Hackathon 2025 using Amazon Q Developer CLI, Amazon Bedrock & Claude 3 Sonnet`
4. **Visibility**: Public ✅
5. **NÃO** marque "Add a README file" (já temos um)
6. **NÃO** marque "Add .gitignore" (já temos um)
7. **NÃO** marque "Choose a license" (por enquanto)
8. Clique em **"Create repository"**

## Passo 2: Conectar repositório local ao GitHub

Após criar o repositório, execute estes comandos:

```bash
cd /mnt/c/Users/igorp/ai-code-generator

# Adicionar o remote origin
git remote add origin https://github.com/SEU_USUARIO/ai-code-generator-hackathon-2025.git

# Fazer push do código
git push -u origin main
```

## Passo 3: Configurar o repositório

### Adicionar Topics (Tags)
No GitHub, vá em Settings > General > Topics e adicione:
- `hackathon-2025`
- `amazon-bedrock`
- `amazon-q-developer`
- `claude-3-sonnet`
- `ai-code-generator`
- `flask`
- `python`
- `aws`
- `artificial-intelligence`
- `code-generation`

### Configurar README
O README já está otimizado com:
- ✅ Badge do Hackathon 2025
- ✅ Informações sobre Amazon Q Developer CLI
- ✅ Instruções de instalação
- ✅ Screenshots (adicionar depois)
- ✅ Documentação completa

### Adicionar License (Opcional)
1. Vá em "Add file" > "Create new file"
2. Digite `LICENSE`
3. Escolha "MIT License" no template
4. Commit o arquivo

## Passo 4: Melhorar o repositório

### Adicionar Screenshots
1. Execute a aplicação: `python app.py`
2. Tire screenshots da interface
3. Crie uma pasta `screenshots/`
4. Adicione as imagens ao README

### Criar Releases
1. Vá em "Releases" > "Create a new release"
2. **Tag**: `v1.0.0`
3. **Title**: `🏆 Hackathon 2025 - AI Code Generator v1.0.0`
4. **Description**: Descreva as funcionalidades principais

### Configurar GitHub Pages (Opcional)
Se quiser hospedar a documentação:
1. Settings > Pages
2. Source: Deploy from a branch
3. Branch: main / docs (se criar pasta docs)

## 🎯 Resultado Final

Seu repositório terá:
- ✅ Código fonte completo
- ✅ Documentação detalhada
- ✅ Instruções de instalação
- ✅ Informações sobre Hackathon 2025
- ✅ Destaque para Amazon Q Developer CLI
- ✅ Tags apropriadas
- ✅ Commits bem organizados

## 📱 Comandos Resumidos

```bash
# Navegar para o projeto
cd /mnt/c/Users/igorp/ai-code-generator

# Adicionar remote (substitua SEU_USUARIO)
git remote add origin https://github.com/SEU_USUARIO/ai-code-generator-hackathon-2025.git

# Push inicial
git push -u origin main

# Para futuras atualizações
git add .
git commit -m "Descrição da mudança"
git push
```

---

**Pronto! Seu projeto estará no GitHub e pronto para impressionar no Hackathon 2025! 🚀**
