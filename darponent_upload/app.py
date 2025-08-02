from flask import Flask, render_template, request, jsonify
import boto3
import json
from botocore.exceptions import ClientError
import os

app = Flask(__name__)

# Configuração do cliente Bedrock
bedrock_client = boto3.client(
    'bedrock-runtime',
    region_name='us-east-1'  # Altere para sua região preferida
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-code', methods=['POST'])
def generate_code():
    try:
        data = request.get_json()
        prompt = data.get('prompt', '')
        
        if not prompt:
            return jsonify({'error': 'Prompt não pode estar vazio'}), 400
        
        # Prompt especializado para Dart e Flutter
        enhanced_prompt = f"""
        Você é um especialista em desenvolvimento Dart e Flutter. Gere código limpo, bem comentado e funcional baseado na seguinte solicitação:
        
        Solicitação: {prompt}
        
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
        
        # Configuração da requisição para o Claude 3 Sonnet
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 4000,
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
        
        return jsonify({
            'success': True,
            'code': generated_code
        })
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'AccessDeniedException':
            return jsonify({
                'error': 'Acesso negado ao Amazon Bedrock. Verifique suas credenciais AWS e permissões.'
            }), 403
        else:
            return jsonify({
                'error': f'Erro do AWS: {e.response["Error"]["Message"]}'
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': f'Erro interno: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
