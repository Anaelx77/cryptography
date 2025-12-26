import unittest
import os
from io import BytesIO
from app import app, derive_key

class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_derive_key(self):
        salt = os.urandom(16)
        password = "testpassword"
        key1 = derive_key(password, salt)
        key2 = derive_key(password, salt)
        self.assertEqual(key1, key2)
        
        salt2 = os.urandom(16)
        key3 = derive_key(password, salt2)
        self.assertNotEqual(key1, key3)

    def test_encrypt_decrypt_flow(self):
        # Create a dummy file
        filename = 'test.txt'
        file_content = b'This is a secret message.'
        password = 'mypassword'
        
        # Test Encryption
        data = {
            'file': (BytesIO(file_content), filename),
            'password': password
        }
        
        response = self.app.post('/encrypt', data=data, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 200)
        
        encrypted_content = response.data
        self.assertNotEqual(encrypted_content, file_content)
        self.assertTrue(len(encrypted_content) > len(file_content)) 
        
        data_decrypt = {
            'file': (BytesIO(encrypted_content), filename + '.enc'),
            'password': password
        }
        
        response_decrypt = self.app.post('/decrypt', data=data_decrypt, content_type='multipart/form-data')
        self.assertEqual(response_decrypt.status_code, 200)
        
        decrypted_content = response_decrypt.data
        self.assertEqual(decrypted_content, file_content)

    def test_decrypt_wrong_password(self):
        filename = 'test.txt'
        file_content = b'This is a secret message.'
        password = 'mypassword'
        wrong_password = 'wrongpassword'
        
        data = {
            'file': (BytesIO(file_content), filename),
            'password': password
        }
        response = self.app.post('/encrypt', data=data, content_type='multipart/form-data')
        encrypted_content = response.data
        
        data_decrypt = {
            'file': (BytesIO(encrypted_content), filename + '.enc'),
            'password': wrong_password
        }
        
        response_decrypt = self.app.post('/decrypt', data=data_decrypt, content_type='multipart/form-data')
        
        self.assertEqual(response_decrypt.status_code, 302) 

if __name__ == '__main__':
    unittest.main()
