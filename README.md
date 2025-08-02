# 🏆 Darponent.ai - Hackathon 2025

> **Gerador de Código Dart & Flutter com IA - Desenvolvido para o Hackathon 2025 utilizando Amazon Q Developer CLI**

**Darponent.ai** é uma aplicação web especializada que utiliza o Amazon Bedrock para gerar código Dart e Flutter automaticamente baseado em descrições em linguagem natural. Este projeto foi criado especialmente para demonstrar o poder da IA generativa da AWS no desenvolvimento mobile.

## 🎯 Hackathon 2025

Este projeto foi desenvolvido como parte do **Hackathon 2025**, demonstrando:
- Integração avançada com serviços AWS
- Uso do **Amazon Q Developer CLI** para desenvolvimento assistido por IA
- Especialização em **Flutter & Dart** para desenvolvimento mobile
- Interface moderna e intuitiva para geração de código
- Foco em produtividade para desenvolvedores Flutter

## ✨ Características

- 🤖 **IA Especializada**: Claude 3 Sonnet otimizado para Dart/Flutter
- 📱 **Foco Mobile**: Especializado em desenvolvimento Flutter
- 🎨 **Interface Moderna**: Design responsivo com tema Flutter
- 📋 **Exemplos Práticos**: Templates prontos para usar
- 🎯 **Syntax Highlighting**: Destaque específico para Dart
- 🚀 **Validação Inteligente**: Verifica se o prompt é relacionado a Flutter/Dart
- 🏆 **Hackathon Ready**: Desenvolvido com Amazon Q Developer CLI

## 🛠️ Tecnologias Utilizadas

### Backend
- **Flask** (Python) - Framework web
- **Amazon Bedrock** - Serviço de IA generativa
- **Claude 3 Sonnet** - Modelo de linguagem especializado
- **Boto3** - SDK da AWS para Python

### Frontend
- **HTML5** - Estrutura moderna
- **CSS3** - Estilos responsivos com tema Flutter
- **JavaScript** - Interatividade e validação
- **Prism.js** - Syntax highlighting para Dart
- **Font Awesome** - Ícones incluindo Flutter

### Especialização
- **Dart** - Linguagem de programação
- **Flutter** - Framework de desenvolvimento mobile
- **Material Design** - Padrões de UI/UX
- **Widgets** - Componentes Flutter

### Desenvolvimento
- **Amazon Q Developer CLI** - Assistente de desenvolvimento IA
- **Python 3.8+** - Linguagem de programação
- **Virtual Environment** - Isolamento de dependências

## 🤖 Amazon Q Developer CLI

Este projeto foi desenvolvido com o auxílio do **Amazon Q Developer CLI**, demonstrando como a IA pode acelerar o desenvolvimento de software:

### Como o Amazon Q ajudou no desenvolvimento:
- **Geração de código**: Criação automática de funções e componentes
- **Debugging assistido**: Identificação e correção de bugs
- **Otimização**: Sugestões de melhorias de performance
- **Documentação**: Geração automática de comentários e documentação
- **Integração AWS**: Configuração simplificada de serviços AWS

### Comandos utilizados:
```bash
# Instalação do Amazon Q CLI
pip install amazon-q-developer-cli

# Uso durante o desenvolvimento
q chat "Como integrar Amazon Bedrock com Flask?"
q chat "Crie uma interface responsiva para geração de código"
q chat "Configure credenciais AWS para Bedrock"
```

## 🏗️ Arquitetura do Projeto

## Pré-requisitos

1. **Conta AWS** com acesso ao Amazon Bedrock
2. **Python 3.8+** instalado
3. **Credenciais AWS** configuradas

## Configuração

### 1. Clone ou baixe o projeto

```bash
cd ai-code-generator
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure as credenciais AWS

Edite o arquivo `.env` com suas credenciais:

```env
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=sua_access_key_aqui
AWS_SECRET_ACCESS_KEY=sua_secret_key_aqui
```

**Ou** configure via AWS CLI:

```bash
aws configure
```

### 4. Habilite o Amazon Bedrock

1. Acesse o console AWS
2. Vá para Amazon Bedrock
3. Habilite o modelo Claude 3 Sonnet na sua região

## Como Executar

```bash
python app.py
```

A aplicação estará disponível em: `http://localhost:5000`

## Como Usar

1. **Digite sua solicitação**: Descreva o código que você quer gerar
   - Exemplo: "Crie uma função Python para calcular fibonacci"
   - Exemplo: "Faça um componente React para um botão"

2. **Clique em "Gerar Código"**: A IA processará sua solicitação

3. **Copie o resultado**: Use o botão "Copiar" para usar o código

## 📱 Exemplos de Prompts

### Widgets Flutter
- "Crie um widget Flutter para um card de produto com imagem, título e preço"
- "Faça um botão customizado com animação de loading"
- "Implemente um widget de formulário de login com validação"
- "Crie um AppBar personalizado com gradiente"

### Telas e Navegação
- "Implemente uma tela de splash screen animada"
- "Crie navegação entre telas usando Navigator"
- "Faça uma tela de perfil do usuário responsiva"
- "Implemente bottom navigation bar com ícones"

### Funcionalidades Dart
- "Crie uma classe Dart para gerenciar estado da aplicação"
- "Implemente um service para fazer requisições HTTP"
- "Faça um modelo de dados com serialização JSON"
- "Crie uma classe para validação de formulários"

### Listas e Dados
- "Implemente um ListView com pull-to-refresh"
- "Crie um GridView responsivo com cards"
- "Faça uma lista infinita com paginação"
- "Implemente busca em tempo real numa lista"

### Animações e UI
- "Crie uma animação de transição entre telas"
- "Implemente um loading spinner customizado"
- "Faça um drawer lateral animado"
- "Crie um sistema de tema dark/light"

## Estrutura do Projeto

```
darponent-ai/
├── app.py                    # Backend Flask especializado em Dart/Flutter
├── requirements.txt          # Dependências Python
├── .env                     # Configurações AWS (não versionar)
├── .env.example             # Template de configurações
├── README.md                # Este arquivo
├── AMAZON_Q_DEVELOPER.md    # Documentação do Amazon Q CLI
├── ROADMAP.md               # Planos futuros
├── templates/
│   └── index.html           # Interface HTML com tema Flutter
├── static/
│   ├── style.css           # Estilos CSS com cores Flutter
│   └── script.js           # JavaScript com validação Dart/Flutter
└── venv/                   # Ambiente virtual Python
```

## Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **IA**: Amazon Bedrock (Claude 3 Sonnet)
- **Styling**: CSS Grid/Flexbox, Font Awesome
- **Syntax Highlighting**: Prism.js

## Solução de Problemas

### Erro de Credenciais AWS
- Verifique se suas credenciais estão corretas no arquivo `.env`
- Certifique-se de que sua conta tem permissões para o Bedrock

### Modelo não disponível
- Verifique se o Claude 3 Sonnet está habilitado na sua região AWS
- Algumas regiões podem não ter todos os modelos disponíveis

### Erro de conexão
- Verifique sua conexão com a internet
- Confirme se o servidor Flask está rodando

## Custos

O uso desta aplicação gera custos no Amazon Bedrock baseados em:
- Número de tokens de entrada (prompt)
- Número de tokens de saída (código gerado)

Consulte a [calculadora de preços AWS](https://calculator.aws) para estimativas.

## Segurança

- Nunca commite o arquivo `.env` com credenciais reais
- Use IAM roles em produção ao invés de access keys
- Implemente rate limiting para uso em produção

## 🏆 Hackathon 2025

### Objetivos do Projeto
- Demonstrar o poder da IA generativa da AWS
- Mostrar a integração entre diferentes serviços AWS
- Criar uma solução prática e útil para desenvolvedores
- Explorar as capacidades do Amazon Q Developer CLI

### Resultados Alcançados
- ✅ Interface intuitiva e responsiva
- ✅ Integração completa com Amazon Bedrock
- ✅ Geração de código em múltiplas linguagens
- ✅ Sistema de cópia e syntax highlighting
- ✅ Documentação completa

## 🤝 Contribuição

Este projeto foi desenvolvido para o **Hackathon 2025** com foco em:
1. Inovação em IA generativa
2. Integração com serviços AWS
3. Experiência do usuário
4. Código limpo e documentado

Sinta-se à vontade para contribuir:
1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é open source e está disponível sob a licença MIT.

## 🙏 Agradecimentos

- **Amazon Web Services** pelos serviços de IA generativa
- **Amazon Q Developer CLI** pelo suporte no desenvolvimento
- **Hackathon 2025** pela oportunidade de inovação
- **Comunidade AWS** pelo suporte e documentação

---

**Desenvolvido com ❤️ para o Hackathon 2025 usando Amazon Q Developer CLI**
