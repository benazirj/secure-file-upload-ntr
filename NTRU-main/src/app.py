from flask import Flask, request
from werkzeug.utils import secure_filename
from ntru encrypt import NtruEncryptor

app = Flask(__name__)

# Generate NTRU encryption keys
ntru_encryptor = NtruEncryptor()

# Define the upload route
@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the request contains a file
    if 'file' not in request.files:
        return 'No file part'

    file = request.files['file']

    # Check if the file name is empty
    if file.filename == '':
        return 'No selected file'

    # Securely save the file to the server
    filename = secure_filename(file.filename)
    file.save(filename)

    # Validate the file (e.g., check file type, size)
    # Add your validation logic here

    # Read the content of the file
    with open(filename, 'rb') as f:
        file_content = f.read()

    # Encrypt the file content using NTRU encryption
    encrypted_content = ntru_encryptor.encrypt(file_content)

    # Save the encrypted file securely to storage
    # Replace this with your secure storage implementation
    with open(f'encrypted_{filename}', 'wb') as encrypted_file:
        encrypted_file.write(encrypted_content)

    return 'File uploaded successfully'

if __name__ == '__main__':
    app.run(debug=True)
