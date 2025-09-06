from flask import Flask, request, render_template_string
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template_string("""
        <h1>URL Fetcher (Selenium)</h1>
        <form action="/fetch" method="post">
            <input type="text" name="url" placeholder="Enter a URL" size="50" required>
            <button type="submit">Fetch</button>
        </form>
    """)

@app.route("/fetch", methods=["POST"])
def fetch():
    url = request.form.get("url")

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  # headless mode
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(
        "--user-agent=Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
    )

    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        content = driver.page_source
        driver.quit()
    except Exception as e:
        content = f"<p><strong>Error:</strong> {e}</p>"

    return f"""
        <div style='padding:10px;background:#eee;'>
            <a href='/'>⬅ Back</a>
        </div>
        <hr>
        {content}
    """
