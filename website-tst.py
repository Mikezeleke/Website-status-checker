import requests
from datetime import datetime


websites=input("Enter a website to check their status: ").strip()



def check_web(url):
    try:

        response= requests.get(url,timeout=5)
        if response.status_code==200:
            return True
        else:
            return False

    except requests.RequestException:
        return False

def log_stats(url,status):
    now= datetime.now().strftime("%Y:%m:%d:%H:%M:%S")
    status_txt= "UP" if status else "DOWN"
    with open("logwebsite_rec.log", "a") as logfile:
        logfile.write(f"{now} - {url} is {status_txt} \n")

def main():
    site = websites.strip()
    if not (site.startswith("http://") or site.startswith("https://")):
        site = "https://" + site
    status = check_web(site)
    log_stats(site, status)
    print(f"{site} is {'UP' if status else 'DOWN'}")

if __name__=="__main__":
    main()







