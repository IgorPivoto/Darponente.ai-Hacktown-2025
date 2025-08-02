# 🚀 Guia de Configuração AWS para Estudos

## Passo 1: Criar Conta AWS Individual
1. Acesse: https://aws.amazon.com
2. Clique "Create an AWS Account"
3. Use email pessoal (não precisa de empresa)
4. Adicione cartão (free tier disponível)

## Passo 2: Acessar Console AWS
1. Faça login no console: https://console.aws.amazon.com
2. Vá para IAM (Identity and Access Management)

## Passo 3: Criar Usuário IAM
1. IAM → Users → Create user
2. Nome: "bedrock-study-user"
3. Marque: "Programmatic access"

## Passo 4: Adicionar Permissões
Anexe estas políticas:
- AmazonBedrockFullAccess
- IAMReadOnlyAccess (opcional)

## Passo 5: Obter Credenciais
Após criar usuário, salve:
- Access Key ID
- Secret Access Key

## Passo 6: Habilitar Bedrock
1. Console AWS → Amazon Bedrock
2. Model access → Request model access
3. Habilitar: Claude 3 Sonnet

## Passo 7: Configurar AWS CLI
Execute: aws configure
- Access Key ID: [sua key]
- Secret Access Key: [sua secret]
- Region: us-east-1
- Output: json

## 💰 Custos (Free Tier)
- Primeiros 12 meses: muitos serviços gratuitos
- Bedrock: ~$0.003 por 1000 tokens (muito barato para estudos)
- Exemplo: 100 gerações de código = ~$1-2

## 🔒 Segurança
- Nunca compartilhe suas credenciais
- Use apenas para estudos
- Delete recursos quando não usar
