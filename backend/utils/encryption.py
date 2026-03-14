from cryptography.fernet import Fernet
import base64
import os

class DataEncryptor:
    """
    Simple encryption utility for patient data
    Uses Fernet symmetric encryption
    """
    
    def __init__(self, key=None):
        """
        Initialize encryptor with encryption key
        
        Args:
            key (bytes): 32-byte encryption key. If None, generates new key
        """
        if key is None:
            self.key = Fernet.generate_key()
        else:
            # Ensure key is properly formatted
            if isinstance(key, str):
                key = key.encode()
            # Pad or truncate to 32 bytes
            key = key.ljust(32, b'\0')[:32]
            # Convert to URL-safe base64 for Fernet
            self.key = base64.urlsafe_b64encode(key)
        
        self.cipher = Fernet(self.key)
    
    def encrypt(self, data):
        """
        Encrypt string data
        
        Args:
            data (str): Data to encrypt
            
        Returns:
            str: Encrypted data
        """
        if not data:
            return data
        
        encrypted = self.cipher.encrypt(data.encode())
        return encrypted.decode()
    
    def decrypt(self, encrypted_data):
        """
        Decrypt string data
        
        Args:
            encrypted_data (str): Encrypted data
            
        Returns:
            str: Decrypted data
        """
        if not encrypted_data:
            return encrypted_data
        
        try:
            decrypted = self.cipher.decrypt(encrypted_data.encode())
            return decrypted.decode()
        except Exception:
            return encrypted_data  # Return as-is if decryption fails


# Global encryptor instance (in production, load key from environment)
encryptor = DataEncryptor()

def encrypt_patient_name(name):
    """Encrypt patient name"""
    return encryptor.encrypt(name)

def decrypt_patient_name(encrypted_name):
    """Decrypt patient name"""
    return encryptor.decrypt(encrypted_name)
