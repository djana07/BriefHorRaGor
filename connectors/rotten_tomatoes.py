from selenium import webdriver

class RottenScraper:
    def __init__(self):
        self.driver = webdriver.Chrome()

    def scrape_movie(self, url):
        self.driver.get(url)

        return {
            "tomatometer": "extract_here",
            "audience_score": "extract_here",
            "consensus": "extract_here"
        }