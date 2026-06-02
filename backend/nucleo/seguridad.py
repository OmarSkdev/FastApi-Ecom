# from passlib.context import CryptContext
import bcrypt

# pwd_contexto = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    # Convierte la contraseña a bytes, genera el salt y crea el hash
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode('utf-8')
    
    

def verificar_password(plain_password: str, hashed_password: str)-> bool:
    # Convierte ambos a bytes y los compara de forma segura
    plain_password_bytes = plain_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)