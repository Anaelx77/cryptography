# CRYPTOGRAPHY

Aplicação web simples (Flask) para criptografar e descriptografar arquivos localmente usando `PBKDF2-HMAC(SHA256)` para derivação de chave e `Fernet` para criptografia simétrica. Interface em português e compatível com Windows, macOS e Linux.

![Screenshot da aplicação](templates/screenshot.png)
## 🌐 Visualização Online

🚀 [Visualizar o site](https://cryptography-black-seven.vercel.app/)

## Funcionalidades
- Criptografar qualquer arquivo com uma senha.
- Descriptografar arquivos `.enc` com a mesma senha.
- Derivação de chave segura com salt aleatório (16 bytes) e 100.000 iterações.
- Feedback de erros via mensagens (flash) na interface.

## Requisitos
- Python 3.10+
- Dependências em `requirements.txt` (Flask, cryptography)

## Instalação (Windows)
```powershell
# Clonar o repositório
# (ou baixe o ZIP e extraia)

# Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## Execução
```powershell
# Com o venv ativado
python app.py
# Acesse em: http://localhost:5000
```

## Como usar
- Navegue até a página inicial.
- Seção "// CRIPTOGRAFAR ARQUIVO":
  - Selecione o arquivo e defina uma senha.
  - Baixe o resultado (`<arquivo>.enc`).
- Seção "// DESCRIPTOGRAFAR ARQUIVO":
  - Envie o arquivo `.enc` e a mesma senha usada na criptografia.
  - Baixe o arquivo restaurado.

## Formato do arquivo criptografado
- Salt (16 bytes) é prefixado aos dados criptografados.
- Estrutura: `salt || fernet(ciphertext)`.
- A senha correta é necessária para derivar a mesma chave e recuperar o conteúdo.

## Estrutura do projeto
```
app.py
requirements.txt
test_app.py
static/
  style.css
templates/
  index.html
  screenshot.png
```

## Notas de segurança
- Não reutilize senhas fracas; use senhas longas e únicas.
- Guarde sua senha com segurança — sem ela, os dados não podem ser recuperados.
- Para produção, substitua `app.secret_key` por um valor seguro via variável de ambiente.

## Tecnologias
- Flask
- cryptography (Fernet, PBKDF2HMAC)

## Licença
Este projeto é fornecido para fins educacionais. Adapte uma licença conforme necessário para seu uso (por exemplo, MIT, Apache-2.0).
