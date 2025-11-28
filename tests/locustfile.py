from locust import HttpUser, task, between


class CaptchaSolverUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def get_root(self):
        """Test root endpoint"""
        self.client.get("/")

    @task(2)
    def health_check(self):
        """Test health check endpoint"""
        self.client.get("/health")

    @task(1)
    def check_balance(self):
        """Test balance check endpoint"""
        self.client.get("/balance")

    @task(1)
    def solve_hcaptcha_demo(self):
        """Test hCaptcha solving with demo"""
        self.client.post(
            "/solve/hcaptcha",
            json={
                "sitekey": "b4c45857-0e23-48e6-9017-e28fff99ffb2",
                "url": "https://nopecha.com/demo/hcaptcha#easy"
            }
        )
