import requests
import sys

def health_check(url):
    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200:
            sys.exit("Service unhealthy")
        print("Service is healthy")
    except Exception as e:
        sys.exit(f"Health check failed: {e}")

if __name__ == "__main__":
    health_check("http://localhost:8900/health")
