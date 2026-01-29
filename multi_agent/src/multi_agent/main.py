from multi_agent.crew import MultiAgent

from dotenv import load_dotenv
load_dotenv()


def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': "Future of AI"
    }

    try:
        MultiAgent().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")