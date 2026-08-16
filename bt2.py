from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = "my_secret_key"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int = 30) -> str:
    payload = data.copy()
    # Tính thời gian hết hạn dạng Unix timestamp (hoặc datetime)
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    payload.update({"exp": expire})
    
    # Mã hóa và ký token
    encoded_jwt = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> dict:
    try:
        # Tự động kiểm tra chữ ký và thời gian hết hạn (exp)
        decoded_payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded_payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token đã hết hạn!")
    except jwt.InvalidTokenError:
        raise ValueError("Token không hợp lệ!")

# Dữ liệu kiểm thử
if __name__ == "__main__":
    token = create_access_token(
        data={
            "sub": "student01@gmail.com",
            "user_id": 1,
            "role": "student"
        },
        expires_minutes=30
    )

    print("Token:", token)
    print("Decoded Payload:", decode_access_token(token))