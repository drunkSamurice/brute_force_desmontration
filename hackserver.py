# test_server.py
from flask import Flask, request, jsonify
import hashlib
from datetime import datetime

app = Flask(__name__)

# Configuration
VALID_CREDENTIALS = {}

def load_credentials(filepath='passlist.txt'):
    """Load valid username:password pairs from passlist.txt"""
    global VALID_CREDENTIALS
    try:
        with open(filepath, 'r') as f:
            for line in f:
                line = line.strip()
                if ':' in line:
                    username, password = line.split(':', 1)
                    if username not in VALID_CREDENTIALS:
                        VALID_CREDENTIALS[username] = []
                    # Store hash for minimal security
                    VALID_CREDENTIALS[username].append(
                        hashlib.sha256(password.encode()).hexdigest()
                    )
        print(f"✓ Loaded credentials for {len(VALID_CREDENTIALS)} user(s)")
        for user in VALID_CREDENTIALS:
            print(f"  - {user} ({len(VALID_CREDENTIALS[user])} password(s))")
    except FileNotFoundError:
        print("ERROR: passlist.txt not found!")
        print("Please create passlist.txt with format: username:password")
        exit(1)

@app.route('/')
def index():
    return '''
    <h1>Authentication Lab Server</h1>
    <p><strong>WARNING: FOR EDUCATIONAL USE ONLY</strong></p>
    <p>This server is for testing authentication in a controlled environment.</p>
    <p>POST to /login with username and password form fields.</p>
    <p>Loaded users: ''' + ', '.join(VALID_CREDENTIALS.keys()) + '''</p>
    <p>Server time: ''' + datetime.now().isoformat() + '''</p>
    '''

@app.route('/login', methods=['POST'])
def login():
    # Log the attempt
    timestamp = datetime.now().isoformat()
    ip = request.remote_addr
    
    # Get credentials from form data
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    # Log attempt
    print(f"[{timestamp}] Login attempt - IP: {ip}, User: {username}, Password: {password[:3]}***")
    
    # Validate
    if not username or not password:
        return jsonify({
            'success': False,
            'message': 'Missing credentials'
        }), 400
    
    # Check credentials
    if username in VALID_CREDENTIALS:
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        if password_hash in VALID_CREDENTIALS[username]:
            print(f"✓ SUCCESS - User {username} logged in")
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'timestamp': timestamp
            }), 200
    
    # Failed authentication
    print(f"✗ FAILED - Invalid credentials for {username}")
    return jsonify({
        'success': False,
        'message': 'Invalid credentials'
    }), 401

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'time': datetime.now().isoformat()}), 200

if __name__ == '__main__':
    print("="*60)
    print("AUTHENTICATION LAB SERVER")
    print("="*60)
    print("⚠️ RUN LOCALLY ONLY ⚠️")
    print("="*60)
    print("\nLoading credentials from passlist.txt...")
    load_credentials()
    print("\nStarting server on http://127.0.0.1:5000")
    print("Press CTRL+C to stop\n")
    
    # Only bind to localhost for safety
    app.run(host='127.0.0.1', port=5000, debug=False)