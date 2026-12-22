"""Print the current topic of the Git practice."""


def build_message(topic: str) -> str:
    return f"Git practice: {topic.strip()}"


if __name__ == "__main__":
    print(build_message("Remote repositories"))
