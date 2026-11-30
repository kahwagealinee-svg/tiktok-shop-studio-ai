class CreditManager:
    """Manage AI content generation credits."""

    def __init__(self, total_credits):
        if total_credits < 0:
            raise ValueError("Invalid credit balance")

        self.total_credits = total_credits
        self.used_credits = 0
        self.failed_credits = 0
        self.history = []

    @property
    def remaining_credits(self):
        return self.total_credits - self.used_credits

    def can_generate(self, cost):
        return 0 < cost <= self.remaining_credits

    def register_generation(self, platform, cost, success=True):
        if not self.can_generate(cost):
            return False

        self.used_credits += cost

        if not success:
            self.failed_credits += cost

        self.history.append({
            "platform": platform,
            "cost": cost,
            "success": success
        })

        return True

    def estimate_generations(self, cost_per_video):
        if cost_per_video <= 0:
            raise ValueError("Cost must be positive")

        return self.remaining_credits // cost_per_video

    def report(self):
        return {
            "total_credits": self.total_credits,
            "used_credits": self.used_credits,
            "remaining_credits": self.remaining_credits,
            "failed_credits": self.failed_credits,
            "total_generations": len(self.history)
        }


if __name__ == "__main__":
    manager = CreditManager(1200)

    manager.register_generation("Kling AI", 48)
    manager.register_generation("Kling AI", 48, False)

    print(manager.report())
    print("Available generations:",
          manager.estimate_generations(48))
