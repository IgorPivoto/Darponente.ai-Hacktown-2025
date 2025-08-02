# 🏆 Gerador de Código com IA Amazon - Hackathon 2025

> **Projeto desenvolvido para o Hackathon 2025 utilizando Amazon Q Developer CLI**

Uma aplicação web inovadora que utiliza o Amazon Bedrock para gerar código automaticamente baseado em descrições em linguagem natural. Este projeto foi criado especialmente para demonstrar o poder da IA generativa da AWS no desenvolvimento de software.

## 🎯 Hackathon 2025

Este projeto foi desenvolvido como parte do **Hackathon 2025**, demonstrando:
- Integração avançada com serviços AWS
- Uso do **Amazon Q Developer CLI** para desenvolvimento assistido por IA
- Implementação de soluções inovadoras com IA generativa
- Interface moderna e intuitiva para geração de código

## ✨ Características

- 🤖 **IA Avançada**: Utiliza o Claude 3 Sonnet via Amazon Bedrock
- 🎨 **Interface Moderna**: Design responsivo e intuitivo
- 📋 **Cópia Fácil**: Botão para copiar código gerado
- 🎯 **Syntax Highlighting**: Destaque de sintaxe automático
- 🚀 **Rápido e Eficiente**: Respostas em tempo real
- 🏆 **Hackathon Ready**: Desenvolvido com Amazon Q Developer CLI

## 🛠️ Tecnologias Utilizadas

### Backend
- **Flask** (Python) - Framework web
- **Amazon Bedrock** - Serviço de IA generativa
- **Claude 3 Sonnet** - Modelo de linguagem avançado
- **Boto3** - SDK da AWS para Python

### Frontend
- **HTML5** - Estrutura moderna
- **CSS3** - Estilos responsivos com gradientes
- **JavaScript** - Interatividade
- **Prism.js** - Syntax highlighting
- **Font Awesome** - Ícones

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

## Exemplos de Prompts

- "Crie uma função JavaScript para validar email"
- "Faça um algoritmo de ordenação em Python"
- "Crie um componente React para um formulário de login"
- "Escreva uma query SQL para buscar usuários ativos"
- "Faça uma função em Java para calcular fatorial"

## Estrutura do Projeto

```
ai-code-generator/
├── app.py              # Backend Flask
├── requirements.txt    # Dependências Python
├── .env               # Configurações (não versionar)
├── README.md          # Este arquivo
├── templates/
│   └── index.html     # Interface HTML
└── static/
    ├── style.css      # Estilos CSS
    └── script.js      # JavaScript frontend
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
