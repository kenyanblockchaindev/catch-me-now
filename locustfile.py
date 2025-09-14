import random
from locust import HttpUser, task, between

# This class defines the behavior of our simulated users.
# The `HttpUser` class gives us a `client` attribute for making HTTP requests.
class SchoolWebsiteUser(HttpUser):
    # This attribute defines a shorter, more aggressive wait time (in seconds) between tasks.
    wait_time = between(0.5, 2)
    
    # A list of common Nova Pioneer pages to browse.
    school_pages = [
        "/kenya/tatucity-primary/",
        "/kenya/tatucity-boys-secondary/",
        "/kenya/tatucity-girls-secondary-old/",
        "/kenya/athiriver-primary/"
    ]

    # The `@task` decorator marks a method as a task for the simulated user.
    # Each user will randomly pick and execute one of these tasks.
    @task
    def homepage(self):
        """
        Simulates a user visiting the Nova Pioneer homepage.
        """
        self.client.get("/", name="Homepage")

    # This task is given a weight of 5, making it the most likely task to be chosen.
    # It simulates users who browse specific school pages frequently.
    @task(5)
    def browse_schools(self):
        """
        Simulates a user browsing different school campus pages.
        The name parameter groups all these requests under a single label in the report.
        """
        page = random.choice(self.school_pages)
        self.client.get(page, name="Browse School Pages")

    @task(2)
    def admissions_inquiry(self):
        """
        Simulates a user visiting the admissions or contact page, which
        might involve loading forms and dynamic content.
        """
        self.client.get("/kenya/admissions/apply-online/", name="Admissions Inquiry Page")
        print("User is on the admissions page.")

    @task
    def about_page(self):
        """
        Simulates a user visiting the About Us page.
        """
        self.client.get("/kenya/about/who-we-are/", name="About Us Page")

    @task
    def careers_page(self):
        """
        Simulates a user visiting the careers page, which might have job listings.
        """
        self.client.get("/careers", name="Careers Page")
    
    @task(1)
    def check_for_crash(self):
        """
        This is our 'hacker' task. It checks if the website has crashed
        and prints a "hacked" message to the console if it finds a failure.
        """
        # The `with self.client.get(...) as response:` block allows us to
        # inspect the response object and mark it as a failure or success.
        with self.client.get("/", name="Check for Crash", catch_response=True) as response:
            # We check if the response status code is in the 5xx range (server errors).
            if 500 <= response.status_code < 600:
                # Mark the request as a failure.
                response.failure("Website is down! It's been 'hacked'!")
                print("\n\n" + "-"*50)
                print("!!! Website CRASH DETECTED !!!")
                print("!!! Status: 'Hacked' (Server is not responding as expected) !!!")
                print("-" * 50 + "\n\n")
            else:
                # Mark the request as a success if the status code is not an error.
                response.success()