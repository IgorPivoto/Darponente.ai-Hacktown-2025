# 🚀 Como Configurar AWS para o Gerador de Código

## 📋 Pré-requisitos
- Conta AWS (individual, não precisa de empresa)
- Cartão de crédito (para verificação, mas usaremos free tier)

## 🔧 Passo a Passo

### 1. Criar/Acessar Conta AWS
- Acesse: https://aws.amazon.com
- Se não tem conta: "Create an AWS Account"
- Se já tem: faça login no console

### 2. Criar Usuário IAM
1. No console AWS, vá para **IAM**
2. Clique em **Users** → **Create user**
3. Nome: `bedrock-user`
4. Marque: **Programmatic access**

### 3. Adicionar Permissões
Anexe estas políticas ao usuário:
- `AmazonBedrockFullAccess`
- `IAMReadOnlyAccess` (opcional)

### 4. Obter Credenciais
Após criar o usuário, você receberá:
- **Access Key ID**: AKIA...
- **Secret Access Key**: wJal...

⚠️ **IMPORTANTE**: Salve essas credenciais em local seguro!

### 5. Habilitar Amazon Bedrock
1. No console AWS, vá para **Amazon Bedrock**
2. Clique em **Model access** (menu lateral)
3. Clique **Request model access**
4. Habilite: **Claude 3 Sonnet**
5. Aguarde aprovação (geralmente instantânea)

### 6. Configurar AWS CLI
Execute no terminal:
```bash
aws configure
```

Insira:
- **AWS Access Key ID**: [sua access key]
- **AWS Secret Access Key**: [sua secret key]  
- **Default region name**: `us-east-1`
- **Default output format**: `json`

### 7. Testar Configuração
```bash
aws sts get-caller-identity
aws bedrock list-foundation-models --region us-east-1
```

## 💰 Custos Estimados (Para Estudos)
- **Free Tier**: Primeiros 12 meses gratuitos
- **Bedrock Claude 3 Sonnet**: 
  - Input: $0.003 por 1K tokens
  - Output: $0.015 por 1K tokens
- **Exemplo prático**: 100 gerações = ~$1-3

## 🔒 Segurança
- Nunca compartilhe suas credenciais
- Use apenas para estudos pessoais
- Delete recursos quando não precisar mais

## ✅ Verificação Final
Se tudo estiver correto, você deve conseguir:
1. `aws sts get-caller-identity` (mostra sua identidade)
2. `aws bedrock list-foundation-models` (lista modelos disponíveis)
3. Executar nossa aplicação com sucesso!
