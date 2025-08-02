from flask import Flask, render_template, request, jsonify
import time
import random

app = Flask(__name__)

# Exemplos de código para demonstração
DEMO_CODES = {
    "python": """def fibonacci(n):
    \"\"\"
    Calcula o n-ésimo número da sequência de Fibonacci
    \"\"\"
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Exemplo de uso
for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")""",
    
    "javascript": """function validateEmail(email) {
    /**
     * Valida se um email tem formato válido
     * @param {string} email - O email a ser validado
     * @returns {boolean} - True se válido, false caso contrário
     */
    const emailRegex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
    return emailRegex.test(email);
}

// Exemplo de uso
const emails = ['test@example.com', 'invalid-email', 'user@domain.org'];
emails.forEach(email => {
    console.log(`${email}: ${validateEmail(email) ? 'Válido' : 'Inválido'}`);
});""",
    
    "react": """import React, { useState } from 'react';

const LoginForm = () => {
    const [formData, setFormData] = useState({
        email: '',
        password: ''
    });
    
    const [errors, setErrors] = useState({});

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: value
        }));
        
        // Limpar erro quando usuário começar a digitar
        if (errors[name]) {
            setErrors(prev => ({
                ...prev,
                [name]: ''
            }));
        }
    };

    const validateForm = () => {
        const newErrors = {};
        
        if (!formData.email) {
            newErrors.email = 'Email é obrigatório';
        } else if (!/\\S+@\\S+\\.\\S+/.test(formData.email)) {
            newErrors.email = 'Email inválido';
        }
        
        if (!formData.password) {
            newErrors.password = 'Senha é obrigatória';
        } else if (formData.password.length < 6) {
            newErrors.password = 'Senha deve ter pelo menos 6 caracteres';
        }
        
        return newErrors;
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        const newErrors = validateForm();
        
        if (Object.keys(newErrors).length === 0) {
            console.log('Login realizado:', formData);
            // Aqui você faria a chamada para a API
        } else {
            setErrors(newErrors);
        }
    };

    return (
        <div className="login-form">
            <h2>Login</h2>
            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label htmlFor="email">Email:</label>
                    <input
                        type="email"
                        id="email"
                        name="email"
                        value={formData.email}
                        onChange={handleChange}
                        className={errors.email ? 'error' : ''}
                    />
                    {errors.email && <span className="error-message">{errors.email}</span>}
                </div>
                
                <div className="form-group">
                    <label htmlFor="password">Senha:</label>
                    <input
                        type="password"
                        id="password"
                        name="password"
                        value={formData.password}
                        onChange={handleChange}
                        className={errors.password ? 'error' : ''}
                    />
                    {errors.password && <span className="error-message">{errors.password}</span>}
                </div>
                
                <button type="submit" className="submit-btn">
                    Entrar
                </button>
            </form>
        </div>
    );
};

export default LoginForm;""",
    
    "sql": """-- Query para buscar usuários ativos com suas informações
SELECT 
    u.id,
    u.nome,
    u.email,
    u.data_cadastro,
    u.ultimo_login,
    p.nome AS perfil,
    COUNT(l.id) AS total_logins
FROM 
    usuarios u
    INNER JOIN perfis p ON u.perfil_id = p.id
    LEFT JOIN logs_login l ON u.id = l.usuario_id 
        AND l.data_login >= DATE_SUB(NOW(), INTERVAL 30 DAY)
WHERE 
    u.ativo = 1
    AND u.data_cadastro >= DATE_SUB(NOW(), INTERVAL 1 YEAR)
GROUP BY 
    u.id, u.nome, u.email, u.data_cadastro, u.ultimo_login, p.nome
HAVING 
    total_logins > 0
ORDER BY 
    u.ultimo_login DESC, total_logins DESC
LIMIT 100;""",
    
    "java": """public class CalculadoraFatorial {
    
    /**
     * Calcula o fatorial de um número usando recursão
     * @param n o número para calcular o fatorial
     * @return o fatorial de n
     * @throws IllegalArgumentException se n for negativo
     */
    public static long fatorialRecursivo(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("Não é possível calcular fatorial de número negativo");
        }
        if (n == 0 || n == 1) {
            return 1;
        }
        return n * fatorialRecursivo(n - 1);
    }
    
    /**
     * Calcula o fatorial de um número usando iteração
     * @param n o número para calcular o fatorial
     * @return o fatorial de n
     * @throws IllegalArgumentException se n for negativo
     */
    public static long fatorialIterativo(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("Não é possível calcular fatorial de número negativo");
        }
        
        long resultado = 1;
        for (int i = 2; i <= n; i++) {
            resultado *= i;
        }
        return resultado;
    }
    
    public static void main(String[] args) {
        // Testando os métodos
        int[] numeros = {0, 1, 5, 10};
        
        System.out.println("Teste de Fatorial:");
        System.out.println("==================");
        
        for (int num : numeros) {
            try {
                long fatRecursivo = fatorialRecursivo(num);
                long fatIterativo = fatorialIterativo(num);
                
                System.out.printf("Fatorial de %d:\\n", num);
                System.out.printf("  Recursivo: %d\\n", fatRecursivo);
                System.out.printf("  Iterativo: %d\\n", fatIterativo);
                System.out.println();
                
            } catch (IllegalArgumentException e) {
                System.out.printf("Erro para %d: %s\\n", num, e.getMessage());
            }
        }
    }
}"""
}

def get_demo_response(prompt):
    """Simula uma resposta da IA baseada no prompt"""
    prompt_lower = prompt.lower()
    
    # Simula tempo de processamento
    time.sleep(random.uniform(1, 3))
    
    if any(word in prompt_lower for word in ['python', 'fibonacci', 'fib']):
        return DEMO_CODES['python']
    elif any(word in prompt_lower for word in ['javascript', 'js', 'email', 'validar']):
        return DEMO_CODES['javascript']
    elif any(word in prompt_lower for word in ['react', 'componente', 'login', 'formulário']):
        return DEMO_CODES['react']
    elif any(word in prompt_lower for word in ['sql', 'query', 'usuários', 'buscar']):
        return DEMO_CODES['sql']
    elif any(word in prompt_lower for word in ['java', 'fatorial']):
        return DEMO_CODES['java']
    else:
        # Resposta genérica
        return f"""# Código gerado para: {prompt}

def exemplo_funcao():
    \"\"\"
    Esta é uma função de exemplo gerada pela IA.
    Baseada no prompt: {prompt}
    \"\"\"
    print("Olá! Este é um exemplo de código gerado.")
    print("Para uma resposta mais específica, tente prompts como:")
    print("- 'Crie uma função Python para calcular fibonacci'")
    print("- 'Faça um componente React para login'")
    print("- 'Escreva uma query SQL para buscar usuários'")
    
    return "Código de exemplo"

# Chamada da função
resultado = exemplo_funcao()
print(f"Resultado: {resultado}")"""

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
        
        # Simula geração de código
        generated_code = get_demo_response(prompt)
        
        return jsonify({
            'success': True,
            'code': generated_code
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Erro interno: {str(e)}'
        }), 500

if __name__ == '__main__':
    print("🚀 Iniciando Gerador de Código - VERSÃO DEMO")
    print("📱 Acesse: http://localhost:5000")
    print("⚠️  Esta é uma versão de demonstração sem AWS")
    print("💡 Experimente prompts como:")
    print("   - 'Crie uma função Python para fibonacci'")
    print("   - 'Faça um componente React para login'")
    print("   - 'Escreva uma query SQL para usuários'")
    print("⏹️  Para parar: Ctrl+C")
    print("")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
