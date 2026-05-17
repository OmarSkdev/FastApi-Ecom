from passlib.context import CryptContext

pwd_contexto = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_contexto.hash(password)

def verificar_password(plain_password: str, hashed_password: str)-> bool:
    return pwd_contexto.verify(plain_password, hashed_password)