import requests
import re


DVWA_URL = "http://127.0.0.1/login.php"
headers = {
    'Host': '127.0.0.1',
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:52.0) Gecko/20100101 Firefox/52.0',
    'Accept': 'Mozilla/5.0 (X11; Linux x86_64; rv:52.0) Gecko/20100101 Firefox/52.0',
    'Accept-Language': 'en-US,en;q=0.5',
    'Referer': 'http://127.0.0.1/dvwa/login.php',
    'Connection': 'close',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Content-Length': '44'
}


def login(username="admin", password="password"):
    payload = {
        'username': username,
        'password': password,
        'Login': 'Login'
    }

    with requests.Session() as c:
        r = c.get('http://127.0.0.1/login.php')
        token = re.search("user_token'\s*value='(.*?)'", r.text).group(1)
        payload['user_token'] = token

        p = c.post('http://127.0.0.1/login.php', data=payload)
        if p.status_code == 200:
            r = c.get('http://127.0.0.1/vulnerabilities/xss_r/')
            print(r.text)
        else:
            print("Unable to Login to the DVQA Website")


if __name__ == '__main__':
    login("admin", "password")
