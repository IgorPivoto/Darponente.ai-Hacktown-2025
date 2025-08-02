document.addEventListener('DOMContentLoaded', function() {
    const promptInput = document.getElementById('promptInput');
    const generateBtn = document.getElementById('generateBtn');
    const copyBtn = document.getElementById('copyBtn');
    const codeOutput = document.getElementById('codeOutput');
    const generatedCode = document.getElementById('generatedCode');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const errorMessage = document.getElementById('errorMessage');

    // Função para definir prompt nos exemplos
    window.setPrompt = function(prompt) {
        promptInput.value = prompt;
        promptInput.focus();
        // Scroll suave para o textarea
        promptInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
    };

    // Event listener para o botão de gerar
    generateBtn.addEventListener('click', generateCode);

    // Event listener para Enter no textarea (Ctrl+Enter para gerar)
    promptInput.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            generateCode();
        }
    });

    // Event listener para o botão de copiar
    copyBtn.addEventListener('click', copyToClipboard);

    async function generateCode() {
        const prompt = promptInput.value.trim();
        
        if (!prompt) {
            showError('Por favor, descreva o código Dart/Flutter que você quer gerar.');
            return;
        }

        // Validação específica para Dart/Flutter
        if (!isDartFlutterRelated(prompt)) {
            showError('Darponent.ai é especializado em Dart e Flutter. Por favor, descreva um código relacionado a essas tecnologias.');
            return;
        }

        // UI feedback
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fab fa-flutter fa-spin"></i> Gerando...';
        loadingSpinner.style.display = 'block';
        errorMessage.style.display = 'none';
        copyBtn.disabled = true;

        try {
            const response = await fetch('/generate-code', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ prompt: prompt })
            });

            const data = await response.json();

            if (data.success) {
                generatedCode.textContent = data.code;
                generatedCode.className = 'language-dart';
                
                // Re-highlight the code
                if (window.Prism) {
                    Prism.highlightElement(generatedCode);
                }
                
                copyBtn.disabled = false;
                
                // Scroll suave para o código gerado
                codeOutput.scrollIntoView({ behavior: 'smooth', block: 'start' });
                
                // Animação de sucesso
                codeOutput.style.animation = 'fadeInUp 0.5s ease-out';
                
            } else {
                showError(data.error || 'Erro ao gerar código');
            }

        } catch (error) {
            showError('Erro de conexão. Verifique sua internet e tente novamente.');
            console.error('Error:', error);
        } finally {
            // Reset UI
            generateBtn.disabled = false;
            generateBtn.innerHTML = '<i class="fab fa-flutter"></i> Gerar Código Dart/Flutter';
            loadingSpinner.style.display = 'none';
        }
    }

    function isDartFlutterRelated(prompt) {
        const dartFlutterKeywords = [
            'dart', 'flutter', 'widget', 'stateless', 'stateful', 'scaffold', 
            'appbar', 'container', 'column', 'row', 'listview', 'gridview',
            'material', 'cupertino', 'provider', 'bloc', 'riverpod', 'getx',
            'navigator', 'route', 'screen', 'page', 'button', 'textfield',
            'card', 'dialog', 'snackbar', 'bottomsheet', 'drawer', 'tabbar',
            'future', 'stream', 'async', 'await', 'http', 'json', 'model',
            'class', 'function', 'method', 'variable', 'list', 'map', 'string',
            'int', 'double', 'bool', 'void', 'main', 'runapp', 'materialapp',
            'theme', 'color', 'padding', 'margin', 'alignment', 'decoration',
            'animation', 'tween', 'controller', 'gesture', 'inkwell', 'hero',
            'slivers', 'customscrollview', 'pageview', 'tabview', 'expansion',
            'chip', 'badge', 'tooltip', 'progress', 'slider', 'switch', 'radio',
            'checkbox', 'dropdown', 'autocomplete', 'datepicker', 'timepicker',
            'camera', 'location', 'storage', 'database', 'firebase', 'api'
        ];
        
        const lowerPrompt = prompt.toLowerCase();
        return dartFlutterKeywords.some(keyword => lowerPrompt.includes(keyword)) ||
               lowerPrompt.includes('mobile') || lowerPrompt.includes('app');
    }

    async function copyToClipboard() {
        try {
            await navigator.clipboard.writeText(generatedCode.textContent);
            
            // Feedback visual
            const originalText = copyBtn.innerHTML;
            copyBtn.innerHTML = '<i class="fas fa-check"></i> Copiado!';
            copyBtn.style.background = '#28a745';
            
            setTimeout(() => {
                copyBtn.innerHTML = originalText;
                copyBtn.style.background = '';
            }, 2000);
            
        } catch (err) {
            // Fallback para navegadores mais antigos
            const textArea = document.createElement('textarea');
            textArea.value = generatedCode.textContent;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand('copy');
            document.body.removeChild(textArea);
            
            // Feedback visual
            const originalText = copyBtn.innerHTML;
            copyBtn.innerHTML = '<i class="fas fa-check"></i> Copiado!';
            copyBtn.style.background = '#28a745';
            
            setTimeout(() => {
                copyBtn.innerHTML = originalText;
                copyBtn.style.background = '';
            }, 2000);
        }
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.style.display = 'block';
        errorMessage.scrollIntoView({ behavior: 'smooth', block: 'center' });
        
        // Auto-hide error after 5 seconds
        setTimeout(() => {
            errorMessage.style.display = 'none';
        }, 5000);
    }

    // Adicionar animações CSS dinamicamente
    const style = document.createElement('style');
    style.textContent = `
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .example-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        
        .flutter-spinner {
            border-color: #02569B transparent #02569B transparent;
        }
    `;
    document.head.appendChild(style);

    // Placeholder dinâmico
    const placeholders = [
        "Crie um widget Flutter para um botão customizado com animação...",
        "Implemente uma tela de login responsiva com validação...",
        "Faça uma classe Dart para gerenciar estado da aplicação...",
        "Crie um ListView com cards personalizados...",
        "Implemente navegação entre telas no Flutter...",
        "Faça um widget de formulário com validação...",
        "Crie uma animação personalizada no Flutter...",
        "Implemente um sistema de tema dark/light..."
    ];

    let placeholderIndex = 0;
    setInterval(() => {
        if (promptInput.value === '') {
            promptInput.placeholder = placeholders[placeholderIndex];
            placeholderIndex = (placeholderIndex + 1) % placeholders.length;
        }
    }, 3000);
});
