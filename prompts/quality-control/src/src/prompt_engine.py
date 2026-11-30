class PromptEngine:
    """Generate structured AI content prompts."""

    TEMPLATES = {
        "mirror_selfie": (
            "Animate the reference model naturally. "
            "Keep the phone in the same hand. "
            "Use subtle fashion poses. "
            "Never turn fully away from the camera."
        ),
        "no_face": (
            "Present the outfit naturally. "
            "Keep the face outside the frame. "
            "Focus on clothing details and movement."
        ),
        "ugc_speaking": (
            "Present the product naturally. "
            "Use authentic British English. "
            "Maintain accurate lip synchronisation."
        ),
        "product_demo": (
            "Demonstrate the product clearly. "
            "Preserve packaging, labels and colours. "
            "Use realistic hand movements."
        )
    }

    CONSTRAINTS = [
        "No anatomical distortions",
        "No product alterations",
        "No background changes",
        "No unnatural movements",
        "No visual artefacts",
        "No camera reframing"
    ]

    def generate(self, content_type, duration=8,
                 aspect_ratio="9:16", details=""):

        if content_type not in self.TEMPLATES:
            raise ValueError("Unsupported content type")

        if duration <= 0:
            raise ValueError("Invalid duration")

        sections = [
            f"Duration: {duration} seconds",
            f"Aspect ratio: {aspect_ratio}",
            "Target resolution: 1080p",
            self.TEMPLATES[content_type],
            details,
            "Constraints:",
            *self.CONSTRAINTS
        ]

        return "\n".join(sections)


if __name__ == "__main__":
    engine = PromptEngine()

    prompt = engine.generate(
        content_type="mirror_selfie",
        duration=8,
        details="Preserve the original outfit and model."
    )

    print(prompt)
