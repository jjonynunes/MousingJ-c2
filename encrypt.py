from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization

class CryptoManager:
 
 def __init__(self , key):
    self.cipher_suite = Fernet(key)
     
 def encrypt(self , json_string):
   try:
      byte_data = json_string.encode('utf-8')
      return self.cipher_suite.encrypt(byte_data)
   
   except Exception as ghy :
     print(f"[!] Encryption Error {ghy}")
     return None

 def decrypt(self , encrypted_bytes):
   try:
     decrypted_bytes = self.cipher_suite.decrypt(encrypted_bytes)
     return decrypted_bytes.decode('utf-8')
   
   except Exception as oip:
     print(f"[!] Decryption Error (Wrong key?) {oip}")

   except TypeError as hg:
     print(f"[!] TypeError: {hg}")
     
     return None

def generate_rsa_keypair():
  
  private_key = rsa.generate_private_key(public_exponent=65537 , key_size=2048)
  public_key = private_key.public_key() 
  
  pem_private = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
  )
  
  pem_public = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
  )  
  
  return pem_private , pem_public

def encrypt_aes_with_rsa(public_key_pem, aes_key_bytes):
  
  rsa_public_key = serialization.load_pem_public_key(public_key_pem)
  encrypted_aes_key = rsa_public_key.encrypt(
        aes_key_bytes , 
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), 
        algorithm=hashes.SHA256(),                  
        label=None
        )
       )
  return encrypted_aes_key 

def decrypt_aes_key_with_rsa(encrypted_aes_key , private_key_pem):
  
  private_key = serialization.load_pem_private_key(private_key_pem , password=None)

  aes_key = private_key.decrypt(
    encrypted_aes_key, 
    padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), 
        algorithm=hashes.SHA256(),                  
        label=None
        )
  )

  return aes_key
  

  
  



    

