#  Testing website handling user-Request
from locust import HttpUser, task, between
class WebsiteUser(HttpUser):

    wait_time = between(1, 5)

    @task
    def visit_homepage(self):
        """ User visiting the homepage."""
        self.client.get("/")
        print("User visited the homepage.")


    @task(3)
    def visit_about_page(self):
        """User visiting the another page."""
        self.client.get("/about")
        print("User visited the about page.")

    @task(5)
    def vist_product_page(self):
        """ User visiting the another page."""
        self.client.get("/product")
        print("User visited the product page.")