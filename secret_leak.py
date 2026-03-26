import os


def get_aws_secret_key() -> str:
    secret = os.getenv("AWS_SECRET_KEY")
    if not secret:
        raise EnvironmentError("AWS_SECRET_KEY is not set")
    return secret


def mask_secret(secret: str) -> str:
    if len(secret) <= 4:
        return "*" * len(secret)
    return f"{secret[:2]}{'*' * (len(secret) - 4)}{secret[-2:]}"


def connect() -> None:
    secret = get_aws_secret_key()
    print(f"Connecting with configured key: {mask_secret(secret)}")
