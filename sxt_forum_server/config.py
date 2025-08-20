import os
base_path = os.path.abspath(os.path.dirname(__file__))

settings = {
    'static_path': os.path.join(base_path, 'forum/static'),
    'static_url_prefix': '/static/',
    'debug': os.getenv('DEBUG', 'True').lower() == 'true'
}

mysql = {
    'database': os.getenv('MYSQL_DB', 'forum'),
    'host': os.getenv('MYSQL_HOST', 'localhost'),
    'port': int(os.getenv('MYSQL_PORT', '3306')),
    'user': os.getenv('MYSQL_USER', 'root'),
    'password': os.getenv('MYSQL_PASSWORD', '123')
}

redis = {
    'host': os.getenv('REDIS_HOST', 'localhost'),
    'port': int(os.getenv('REDIS_PORT', '6379')),
    'db': int(os.getenv('REDIS_DB', '0'))
}

email = {
    'uname': os.getenv('EMAIL_USER', 'you@example.com'),
    'pwd': os.getenv('EMAIL_PASSWORD', '')
}

secret = os.getenv('SECRET_KEY', 'change-me-in-production')
jwt_exp = int(os.getenv('JWT_EXPIRATION_DELTA', str(7 * 24 * 3600)))