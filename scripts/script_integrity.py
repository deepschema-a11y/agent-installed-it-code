"""script_integrity.py - external script tags without an integrity attribute."""
import re

def missing(html):
    tags = re.findall(r"<script\b[^>]*>", html)
    return [t for t in tags
            if re.search(r'src="https?://', t) and "integrity=" not in t]

if __name__ == "__main__":
    print(missing('<script src="https://cdn.example/x.js"></script>'
                  '<script src="/app.js"></script>'))
