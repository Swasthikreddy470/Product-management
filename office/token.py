from jose import JWTError,jwt   
from datetime import datetime,timedelta
from . import schemas
SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

def verify_token(token:str,credentials_exception):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username : str = payload.get('sub')

        if username is None:
            raise credentials_exception
        
        token_data = schemas.TokenData(username=username)
        
        return token_data
    
    except JWTError:
        raise credentials_exception
    