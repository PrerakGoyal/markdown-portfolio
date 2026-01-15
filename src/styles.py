def generate_css() -> str:
    return """
body {
    font-family: Arial, sans-serif;
    background: #f5f5f5;
    margin: 0;
}

header {
    background: #667eea;
    color: white;
    padding: 2rem;
    text-align: center;
}

main {
    max-width: 900px;
    margin: auto;
    padding: 2rem;
}

a {
    color: #667eea;
    text-decoration: none;
}

.card {
    background: white;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    border-radius: 6px;
}

.tag {
    background: #e3e8ff;
    padding: 0.3rem 0.6rem;
    margin-right: 0.4rem;
    border-radius: 12px;
    font-size: 0.8rem;
}
"""
