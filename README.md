# Detectory

Automated XSS vulnerability scanner built as part of the Advanced Certification 
Program in Cyber Security and Cyber Defense at IIT Kanpur.

Crawls a target website, extracts all forms, and tests each one against a 
configurable payload list. Prints vulnerable endpoints with form details.

---

## What it does

1. Crawls a target URL and collects internal links up to a configurable limit
2. For each link, extracts all HTML forms and their input fields
3. Submits each XSS payload from `payloads/xss.txt` into every text and 
   search input
4. Flags any form where the payload is reflected in the response

---

## Payloads

`payloads/xss.txt` contains a default set covering common XSS vectors:

- Inline event handlers (`onload`, `onerror`, `onmouseover`)
- Script tag injection including obfuscated variants
- SVG and image tag vectors
- Quote and bracket escape sequences

Add your own payloads to the file, one per line separated by commas.

---

## Usage
```sh
pip install -r requirements.txt
python detectory/main.py
```

The target URL and crawl limit are set in `main.py`:
```python
run_code("https://target-url.com/search.php?q=", max_limit=10)
```

To test against a local DVWA instance:
```sh
python detectory/dvwa_test.py
```

---

## Output

Crawled URLs are written to `final_url_list.txt`. For each URL, results 
print to stdout:
```
[+] Detected 2 forms on https://target.com/search
[+] XSS Detected on https://target.com/search
[*] Form details: {'action': '/search', 'method': 'get', 'inputs': [...]}
website is vulnerable for XSS Payload: <script>alert(1)</script>
```

---

## Structure
```
detectory/
├── detectory/
│   ├── main.py           entry point; runs crawler then scanner
│   ├── crawler.py        crawls a URL and returns internal links
│   ├── xss_scanner.py    extracts forms, submits payloads, flags reflections
│   └── dvwa_test.py      test harness for local DVWA instance
└── payloads/
    └── xss.txt           XSS payload list
```

---

## Environment

Python 3.10; bs4, requests.
```sh
pip install -r requirements.txt
```

---

## Legal

Only run against systems you own or have explicit permission to test.