# JWT 配置

# 用于生成和验证 JWT 的密钥
SECRET_KEY = "your-256-bit-secret-key"

# JWT 签名算法
ALGORITHM = "HS256"

# Access Token 有效期（单位：分钟）
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7