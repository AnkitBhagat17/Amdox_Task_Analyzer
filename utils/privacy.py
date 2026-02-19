"""
Privacy utilities for data anonymization and encryption
"""

import hashlib
import json
from cryptography.fernet import Fernet
import config


class PrivacyManager:
    """Manages data privacy and anonymization"""
    
    def __init__(self):
        self.encryption_key = self._get_or_create_key()
        self.cipher = Fernet(self.encryption_key)
    
    def _get_or_create_key(self):
        """Get or create encryption key"""
        key_file = config.DATA_DIR / ".encryption_key"
        
        if key_file.exists():
            with open(key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            return key
    
    def anonymize_user_id(self, user_id):
        """
        Anonymize user ID using SHA-256 hashing
        This is one-way, so original ID cannot be recovered
        """
        if not config.ENABLE_ANONYMIZATION:
            return user_id
        
        return hashlib.sha256(user_id.encode()).hexdigest()[:16]
    
    def anonymize_user_name(self, user_name):
        """
        Anonymize user name by replacing with generic identifier
        """
        if not config.ENABLE_ANONYMIZATION:
            return user_name
        
        # Generate consistent anonymous name based on hash
        hash_val = hashlib.md5(user_name.encode()).hexdigest()[:6]
        return f"Employee_{hash_val}"
    
    def encrypt_data(self, data):
        """
        Encrypt sensitive data
        """
        if isinstance(data, str):
            data = data.encode()
        elif isinstance(data, dict):
            data = json.dumps(data).encode()
        
        return self.cipher.encrypt(data).decode()
    
    def decrypt_data(self, encrypted_data):
        """
        Decrypt encrypted data
        """
        if isinstance(encrypted_data, str):
            encrypted_data = encrypted_data.encode()
        
        decrypted = self.cipher.decrypt(encrypted_data)
        
        try:
            return json.loads(decrypted.decode())
        except json.JSONDecodeError:
            return decrypted.decode()
    
    def sanitize_text_input(self, text):
        """
        Remove personally identifiable information from text
        """
        import re
        
        # Remove email addresses
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', 
                     '[EMAIL]', text)
        
        # Remove phone numbers
        text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', 
                     '[URL]', text)
        
        return text
    
    def get_privacy_report(self):
        """
        Generate privacy compliance report
        """
        return {
            "anonymization_enabled": config.ENABLE_ANONYMIZATION,
            "data_retention_days": config.DATA_RETENTION_DAYS,
            "encryption_enabled": True,
            "pii_removal": True,
            "compliance_features": [
                "User ID hashing",
                "Name anonymization",
                "Data encryption",
                "Automated data deletion",
                "PII sanitization"
            ]
        }
