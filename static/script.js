document.addEventListener('DOMContentLoaded', function() {
    const promptInput = document.getElementById('promptInput');
    const generateBtn = document.getElementById('generateBtn');
    const copyBtn = document.getElementById('copyBtn');
    const codeOutput = document.getElementById('codeOutput');
    const generatedCode = document.getElementById('generatedCode');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const errorMessage = document.getElementById('errorMessage');

    // Event listeners
    generateBtn.addEventListener('click', generateCode);
    copyBtn.addEventListener('click', copyCode);
    
    // Allow Enter + Ctrl to generate code
    promptInput.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            generateCode();
        }
    });

    async function generateCode() {
        const prompt = promptInput.value.trim();
        
        if (!prompt) {
            showError('Por favor, digite uma descrição do código que você quer gerar.');
            return;
        }

        // UI updates
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Gerando...';
        loadingSpinner.style.display = 'flex';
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
                displayCode(data.code);
                copyBtn.disabled = false;
            } else {
                showError(data.error || 'Erro desconhecido ao gerar código.');
            }

        } catch (error) {
            console.error('Erro:', error);
            showError('Erro de conexão. Verifique se o servidor está rodando.');
        } finally {
            // Reset UI
            generateBtn.disabled = false;
            generateBtn.innerHTML = '<i class="fas fa-magic"></i> Gerar Código';
            loadingSpinner.style.display = 'none';
        }
    }

    function displayCode(code) {
        generatedCode.textContent = code;
        
        // Try to detect language and apply syntax highlighting
        const language = detectLanguage(code);
        generatedCode.className = `language-${language}`;
        
        // Apply syntax highlighting if Prism is available
        if (typeof Prism !== 'undefined') {
            Prism.highlightElement(generatedCode);
        }
        
        // Scroll to code output
        codeOutput.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    function detectLanguage(code) {
        // Simple language detection based on common patterns
        if (code.includes('def ') || code.includes('import ') || code.includes('print(')) {
            return 'python';
        } else if (code.includes('function ') || code.includes('const ') || code.includes('let ')) {
            return 'javascript';
        } else if (code.includes('public class') || code.includes('System.out.println')) {
            return 'java';
        } else if (code.includes('#include') || code.includes('int main')) {
            return 'cpp';
        } else if (code.includes('<?php') || code.includes('echo ')) {
            return 'php';
        } else if (code.includes('<html') || code.includes('<div')) {
            return 'html';
        } else if (code.includes('SELECT ') || code.includes('FROM ')) {
            return 'sql';
        } else if (code.includes('package ') && code.includes('func ')) {
            return 'go';
        } else if (code.includes('fn ') || code.includes('let mut')) {
            return 'rust';
        }
        return 'text';
    }

    async function copyCode() {
        try {
            const codeText = generatedCode.textContent;
            await navigator.clipboard.writeText(codeText);
            
            // Visual feedback
            const originalText = copyBtn.innerHTML;
            copyBtn.innerHTML = '<i class="fas fa-check"></i> Copiado!';
            copyBtn.classList.add('copied');
            
            setTimeout(() => {
                copyBtn.innerHTML = originalText;
                copyBtn.classList.remove('copied');
            }, 2000);
            
        } catch (error) {
            console.error('Erro ao copiar:', error);
            
            // Fallback for older browsers
            const textArea = document.createElement('textarea');
            textArea.value = generatedCode.textContent;
            document.body.appendChild(textArea);
            textArea.select();
            
            try {
                document.execCommand('copy');
                showSuccess('Código copiado para a área de transferência!');
            } catch (fallbackError) {
                showError('Não foi possível copiar o código. Tente selecionar e copiar manualmente.');
            }
            
            document.body.removeChild(textArea);
        }
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.style.display = 'block';
        errorMessage.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }

    function showSuccess(message) {
        // Create temporary success message
        const successDiv = document.createElement('div');
        successDiv.className = 'success-message';
        successDiv.style.cssText = `
            background: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #c3e6cb;
            margin: 10px 0;
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 1000;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        `;
        successDiv.textContent = message;
        
        document.body.appendChild(successDiv);
        
        setTimeout(() => {
            successDiv.remove();
        }, 3000);
    }

    // Auto-resize textarea
    promptInput.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 200) + 'px';
    });

    // Focus on input when page loads
    promptInput.focus();
});
