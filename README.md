# CryptoVault-AI

CryptoVault-AI is a Flask-based password vault. It supports user registration and login, storing and searching website credentials, activity logs, password generation and strength checks, and a JSON backup. Vault passwords are encrypted with Fernet; account passwords are hashed. The password strength check is rule-based.

## What to change before running

The repository omits private keys and local runtime data and removes the Flask secret. The included `requirements.txt` is empty, so install the dependencies and configure a new secret locally.

### 1. Install dependencies

Install Python 3. From the repository root, create and activate a virtual environment, then install the dependencies. On Windows PowerShell: `python -m venv .venv`, then `.\.venv\Scripts\Activate.ps1`, then `python -m pip install Flask Flask-SQLAlchemy cryptography pycryptodome`.

### 2. Configure the Flask secret

Generate a strong, private secret and set it as the `FLASK_SECRET_KEY` environment variable on your machine. In `config.py`, replace `SECRET_KEY = None` with `SECRET_KEY = os.environ["FLASK_SECRET_KEY"]`. In `app.py`, remove `app.secret_key = None`, which otherwise overrides the configuration. Do not commit the secret.

In PowerShell, `$env:FLASK_SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"` sets a fresh secret for the current session. Store a persistent value securely if sessions must survive restarts.

### 3. Initialize or restore local data

For a fresh installation, `crypto/aes.py` creates `keys/aes.key` if it is missing, and the app creates SQLite tables on startup. Keep the key and database safe and private. The database URI is configured in `config.py`.

To recover existing encrypted entries, restore the original database and matching `keys/aes.key` from a secure backup before starting. A new key cannot decrypt old data. The optional RSA key-generation route writes a new pair in `keys/`; protect the private key and avoid overwriting keys you need.

### 4. Run locally

From the repository root, run `python app.py` and open `http://127.0.0.1:5000/`. Register or log in to use the vault. The app currently starts with Flask debug mode enabled; disable debug mode before deploying.

## Local data and security

Do not publish `keys/`, the SQLite database, `backup.json`, virtual environments, or other local runtime data. Backups contain credential-related information and must be protected. This is a project prototype; review its security and replace the password generator's non-cryptographic random source before using it for real credentials or exposing it publicly.
