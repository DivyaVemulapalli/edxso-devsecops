from locust import HttpUser, task, between


class VideoAPIUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def check_health(self):
        self.client.get("/health")

    @task
    def check_credits(self):
        self.client.get("/api/credits/demo-user-1")