#!/usr/bin/env python3
"""Runs tests/health_test.html in a headless Chrome, Chromium or Edge. Needs nothing else.

Without one of these browsers: run `python3 -m http.server` in the project folder and open
http://localhost:8000/tests/health_test.html in any browser.
"""
import functools, html, http.server, os, pathlib, re, shutil, subprocess, sys, tempfile, threading

# Chrome first: Ubuntu lets it start its sandbox, but not every Chromium.
names = ['google-chrome', 'chromium', 'chromium-browser', 'chrome', 'msedge',
         '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
         r'C:\Program Files\Google\Chrome\Application\chrome.exe']
browser = os.environ.get('CHROME') or next((p for p in map(shutil.which, names) if p), None)
if not browser:
    sys.exit(__doc__)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


root = pathlib.Path(__file__).resolve().parent.parent
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(root)))
threading.Thread(target=server.serve_forever, daemon=True).start()
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
    done = subprocess.run([browser, '--headless', '--disable-gpu', f'--user-data-dir={profile}', '--virtual-time-budget=20000',
                           '--dump-dom', f'http://127.0.0.1:{server.server_port}/tests/health_test.html'],
                          capture_output=True, text=True, encoding='utf-8', timeout=120)
out = re.search(r'<pre id="out">(.*?)</pre>', done.stdout, re.S)
print(html.unescape(out.group(1)) if out else f'the test page did not load in {browser}:\n{done.stderr[-2000:]}')
sys.exit(0 if '<title>PASSED</title>' in done.stdout else 1)
