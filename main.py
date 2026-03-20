#!/usr/bin/env python3
import crawler
import xss_scanner


def run_code(url, max_limit):
    print("*" * 50)
    print("Welcome to Capstone Project - Web Vulnerable Scan")
    print("*" * 50)
    final_links = get_all_urls.web_crawl(url, max_limit)
    print("Total Internal Links: ", + len(final_links))
    print(final_links)

    try:
        print("Creating file with all the links : filename: final_url_list.txt")
        with open('final_url_list.txt', 'w') as file:
            for each in final_links:
                file.write("%s\n" % each)
    except IOError as x:
        print('error', x.message)

    print("Checking XSS Vulnerability on the website: ")
    with open('final_url_list.txt','r') as file:
        all_contents = file.readlines()
    for each in all_contents:
        xss_vulnerabilities.scan_website(each)
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    run_code("http://www.jst-india.com/search.php?searchString",1)

