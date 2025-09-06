# View as Google

View-as-google is a Python Flask webapp that allows you to view a website in the way Googlebot does. 
It fetches web pages using Selinium Webdriver and headless Chrome patched with Googlebot useragent 
allowing for the most natural pageview simulation. It does not work everywhere as some sites check 
for Google IP ranges.

Interestingly this seems to bypass paywalls on some news vendors...

### How to run

1. install docker desktop
2. run "docker-compose up -d" in the root of this project
3. navigate your browser to "http://localhost:5000"
