import os
import base64
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from io import BytesIO

app = Flask(__name__)
app.secret_key = 'super_secret_hacker_key'  # Needed for flash messages

def derive_key(password: str, salt: bytes) -> bytes:
    """Derives a Fernet-compatible key from a password and salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt_file():
    if 'file' not in request.files or 'password' not in request.form:
        flash('Arquivo ou senha faltando')
        return redirect(url_for('index'))
    
    file = request.files['file']
    password = request.form['password']
    
    if file.filename == '':
        flash('Nenhum arquivo selecionado')
        return redirect(url_for('index'))
    
    if not password:
        flash('Nenhuma senha fornecida')
        return redirect(url_for('index'))

    try:
        file_data = file.read()
        
        # Generate a random 16-byte salt
        salt = os.urandom(16)
        
        # Derive key
        key = derive_key(password, salt)
        
        # Encrypt data
        f = Fernet(key)
        encrypted_data = f.encrypt(file_data)
        
        # Prepend salt to the encrypted data
        output_data = salt + encrypted_data
        
        # Create a BytesIO object to send the file
        output_io = BytesIO(output_data)
        
        # Determine output filename
        original_filename = file.filename
        output_filename = original_filename + ".enc"
        
        return send_file(
            output_io,
            as_attachment=True,
            download_name=output_filename,
            mimetype='application/octet-stream'
        )

    except Exception as e:
        flash(f'Falha na criptografia: {str(e)}')
        return redirect(url_for('index'))

@app.route('/decrypt', methods=['POST'])
def decrypt_file():
    if 'file' not in request.files or 'password' not in request.form:
        flash('Arquivo ou senha faltando')
        return redirect(url_for('index'))
    
    file = request.files['file']
    password = request.form['password']
    
    if file.filename == '':
        flash('Nenhum arquivo selecionado')
        return redirect(url_for('index'))
        
    if not password:
        flash('Nenhuma senha fornecida')
        return redirect(url_for('index'))

    try:
        # Read all data
        file_content = file.read()
        
        if len(file_content) < 16:
             flash('Formato de arquivo inválido')
             return redirect(url_for('index'))

        # Extract salt (first 16 bytes)
        salt = file_content[:16]
        encrypted_data = file_content[16:]
        
        # Derive key
        key = derive_key(password, salt)
        
        # Decrypt data
        f = Fernet(key)
        decrypted_data = f.decrypt(encrypted_data)
        
        output_io = BytesIO(decrypted_data)
        
        # Restore filename (remove .enc if present)
        original_filename = file.filename
        if original_filename.endswith('.enc'):
            output_filename = original_filename[:-4]
        else:
            output_filename = "decrypted_" + original_filename
            
        return send_file(
            output_io,
            as_attachment=True,
            download_name=output_filename,
            mimetype='application/octet-stream'
        )

    except Exception as e:
        # Most likely wrong password or corrupted file
        flash('Falha na descriptografia. Senha incorreta ou arquivo corrompido.')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
