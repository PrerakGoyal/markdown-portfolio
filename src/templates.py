def index_template(cards: str) -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>My Portfolio</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
<header>
    <h1>My Portfolio</h1>
</header>
<main>
    {cards}
</main>
</body>
</html>
"""

def project_template(title, date, tags, content) -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
<header>
    <h1>{title}</h1>
    <p>{date}</p>
</header>
<main>
    <a href="index.html">← Back</a>
    <div>{tags}</div>
    <article>{content}</article>
</main>
</body>
</html>
"""
