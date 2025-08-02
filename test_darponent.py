#!/usr/bin/env python3
import boto3
import json
from botocore.exceptions import ClientError

def test_darponent_ai():
    try:
        # Configuração do cliente Bedrock
        bedrock_client = boto3.client(
            'bedrock-runtime',
            region_name='us-east-1'
        )
        
        # Prompt de teste específico para Flutter
        test_prompt = "Crie um widget Flutter para um botão customizado com ícone e animação de loading"
        
        # Prompt especializado para Dart e Flutter
        enhanced_prompt = f"""
        Você é um especialista em desenvolvimento Dart e Flutter. Gere código limpo, bem comentado e funcional baseado na seguinte solicitação:
        
        Solicitação: {test_prompt}
        
        IMPORTANTE: 
        - Forneça APENAS código Dart/Flutter
        - Use as melhores práticas do Flutter/Dart
        - Inclua imports necessários quando relevante
        - Adicione comentários explicativos
        - Siga o padrão de nomenclatura do Dart (camelCase para variáveis, PascalCase para classes)
        - Use widgets modernos e eficientes
        - Considere responsividade quando aplicável
        - Para widgets, use StatelessWidget ou StatefulWidget conforme apropriado
        
        O código deve ser:
        - Limpo e bem estruturado
        - Comentado quando necessário
        - Funcional e pronto para uso
        - Seguindo as convenções do Flutter/Dart
        - Otimizado para performance
        """
        
        print("🚀 Teste de Integração - Darponent.ai")
        print("=" * 60)
        print("🧪 Testando conexão com Amazon Bedrock...")
        print(f"📱 Prompt de teste Flutter: {test_prompt}")
        print("⏳ Enviando requisição...")
        
        # Configuração da requisição para o Claude 3 Sonnet
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "messages": [
                {
                    "role": "user",
                    "content": enhanced_prompt
                }
            ],
            "temperature": 0.3,
            "top_p": 0.9
        }
        
        # Chamada para o Bedrock
        response = bedrock_client.invoke_model(
            modelId='anthropic.claude-3-sonnet-20240229-v1:0',
            body=json.dumps(body),
            contentType='application/json'
        )
        
        # Processamento da resposta
        response_body = json.loads(response['body'].read())
        generated_code = response_body['content'][0]['text']
        
        print("✅ Sucesso! Darponent.ai funcionando perfeitamente!")
        print("🤖 Código Flutter/Dart gerado:")
        print("-" * 60)
        print(generated_code)
        print("-" * 60)
        
        # Verificar se o código contém elementos Flutter/Dart
        flutter_keywords = ['Widget', 'StatelessWidget', 'StatefulWidget', 'flutter', 'dart', 'import']
        has_flutter_content = any(keyword in generated_code for keyword in flutter_keywords)
        
        if has_flutter_content:
            print("🎯 Validação: Código contém elementos Flutter/Dart ✅")
        else:
            print("⚠️  Aviso: Código pode não ser específico para Flutter/Dart")
        
        return True
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'AccessDeniedException':
            print("❌ Erro: Acesso negado ao Amazon Bedrock")
            print("💡 Verifique se:")
            print("   - Suas credenciais AWS estão corretas")
            print("   - Você tem permissões para usar o Bedrock")
            print("   - O modelo Claude 3 Sonnet está habilitado na sua conta")
        else:
            print(f"❌ Erro do AWS: {e.response['Error']['Message']}")
        return False
            
    except Exception as e:
        print(f"❌ Erro interno: {str(e)}")
        return False

def test_flutter_validation():
    """Testa a validação de prompts Flutter/Dart"""
    print("\n🔍 Testando validação de prompts...")
    
    # Simular a função de validação do JavaScript
    def is_dart_flutter_related(prompt):
        dart_flutter_keywords = [
            'dart', 'flutter', 'widget', 'stateless', 'stateful', 'scaffold', 
            'appbar', 'container', 'column', 'row', 'listview', 'gridview',
            'material', 'cupertino', 'provider', 'bloc', 'riverpod', 'getx',
            'navigator', 'route', 'screen', 'page', 'button', 'textfield',
            'card', 'dialog', 'snackbar', 'bottomsheet', 'drawer', 'tabbar'
        ]
        
        lower_prompt = prompt.lower()
        return any(keyword in lower_prompt for keyword in dart_flutter_keywords)
    
    # Testes de validação
    test_cases = [
        ("Crie um widget Flutter", True),
        ("Faça uma função Python", False),
        ("Implemente um botão no Flutter", True),
        ("Crie uma query SQL", False),
        ("Faça um StatefulWidget", True),
        ("Desenvolva um app mobile", True),
    ]
    
    for prompt, expected in test_cases:
        result = is_dart_flutter_related(prompt)
        status = "✅" if result == expected else "❌"
        print(f"{status} '{prompt}' -> {result} (esperado: {expected})")
    
    print("🎯 Validação de prompts testada!")

if __name__ == "__main__":
    print("🏆 Darponent.ai - Teste de Integração Hackathon 2025")
    print("📱 Especialista em Flutter & Dart com Amazon Bedrock")
    print("=" * 70)
    
    # Teste principal
    success = test_darponent_ai()
    
    # Teste de validação
    test_flutter_validation()
    
    if success:
        print("\n🎉 Darponent.ai está funcionando perfeitamente!")
        print("🚀 Você pode executar a aplicação com:")
        print("   python app.py")
        print("\n📱 Acesse: http://localhost:5000")
        print("🎯 Pronto para o Hackathon 2025!")
    else:
        print("\n🔧 Corrija os erros acima antes de executar a aplicação.")
        print("📚 Consulte a documentação em README.md")
