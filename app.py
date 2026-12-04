cat > app.py <<'EOF'
"""MoviWeb: eine Webanwendung für persönliche Filmlisten."""

from flask import Flask

app = Flask(__name__)


if __name__ == "__main__":
    app.run(debug=True)
EOF