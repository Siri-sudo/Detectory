import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

internal_urls = set()


def _is_valid_url(url):
    parsed_url = urlparse(url)
    return bool(parsed_url.netloc) and bool(parsed_url.scheme)


def _get_all_website_link(url):
    final_all_url = set()

    domain_name = urlparse(url).netloc
    soup = BeautifulSoup(requests.get(url).content, "html.parser", from_encoding="iso-8859-1")
    for each_anchor_tag in soup.findAll("a"):
        href = each_anchor_tag.get("href")
        if href == "" or href is None:
            continue
        # if urlparse(url).scheme is None:
        #     href = urljoin(url, href)
        href = urljoin(url, href)
        if not _is_valid_url(href):
            continue
        if href in internal_urls:
            continue
        if domain_name not in href:
            continue
        final_all_url.add(href)
        internal_urls.add(href)
    return final_all_url


total_urls_visited = 0


def web_crawl(url, max_url=10):
    # global total_urls_visited
    # total_urls_visited += 1
    # links = _get_all_website_link(url)
    # max_limit = False
    # for each_link in links:
    #     if total_urls_visited > max_url:
    #         print("Reached Max Limit....")
    #         max_limit = True
    #     if max_limit: break
    #     web_crawl(each_link, max_url=10)
    # return links
    links = _get_all_website_link(url)
    urls_sets = set()
    for i in range(max_url):
        if len(urls_sets) == max_url:
            break
        else:
            urls_sets.add(list(links)[i])  #list(links)[i]
    return urls_sets
if __name__ == "__main__":
    final_links = web_crawl("http://www.jst-india.com/search.php?searchString")
    print("Total Internal Links: ", + len(internal_urls))
    print(internal_urls)
    with open('final_url_list.txt','w') as file:
        for each in final_links:
            file.write("%s\n" %each)


