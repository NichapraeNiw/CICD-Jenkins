import subprocess, sys

def test_app_output():
    out = subprocess.run([sys.executable, "app.py"], capture_output=True, text=True).stdout
    assert "Hello, Jenkins!" in out