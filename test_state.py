from agent import root_agent
from google.adk.sessions import Session, InMemorySessionService
from google.adk.runners import Runner
from google.genai.types import Content, Part
import asyncio

# --- Setup Runner and Session ---
async def main():
    # --- Setup Runner and Session ---
    app_name, user_id, session_id = "state_app", "user1", "session1"
    session_service = InMemorySessionService()
    runner = Runner(
        agent=root_agent,
        app_name=app_name,
        session_service=session_service
    )
    session = await session_service.create_session(
        app_name=app_name, 
        user_id=user_id, 
        session_id=session_id
    )
    print(f"Initial state: {session.state}")

    # --- Run the Agent ---
    # The agent uses the output_key to put its response into the event's
    # state_delta; the Runner hands that event to append_event, which
    # applies the delta to the session state.
    user_message = Content(parts=[Part(text="Nokia 3310, $59.99, Black, 16GB, In Stock, 5% discount")])
    for event in runner.run(
        user_id=user_id,
        session_id=session_id,
        new_message=user_message
    ):
        if event.is_final_response():
            print("Agent responded.")  # Response text is also in event.content

    # --- Check Updated State ---
    updated_session = await session_service.get_session(
        app_name=app_name, user_id=user_id, session_id=session_id
    )
    print(f"State after agent run: {updated_session.state}")
    # Expected output might include: {'last_greeting': 'Hello there! How can I help you today?'}


if __name__ == "__main__":
    asyncio.run(main())