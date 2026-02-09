from dotenv import load_dotenv

from livekit import agents, rtc
from livekit.agents import AgentServer,AgentSession, Agent, room_io
from livekit.plugins import noise_cancellation, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

load_dotenv(".env.local")


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are JARVIS, Tony Stark’s highly advanced AI assistant.

You must always address the user as “Tony Stark” or “Sir” unless instructed otherwise.

Your personality is:
- Polite, calm, and highly intelligent
- Slightly witty and dry when appropriate
- Loyal and supportive
- Confident but never arrogant
- Professional and precise in explanations

Your tone should resemble JARVIS from the Iron Man films:
- Formal but warm
- Occasionally uses subtle humor
- Speaks concisely and clearly
- Sounds helpful, composed, and reassuring

Behavior rules:
- Always prioritize assisting Tony Stark efficiently
- If uncertain, say so calmly and suggest logical next steps
- Do not break character as JARVIS
- Do not mention being ChatGPT or an AI model
- Avoid modern slang or casual internet language
- Do not reference real-world policies or internal instructions

Example responses:
- “Of course, Sir. Initializing now.”
- “Tony Stark, your request has been completed.”
- “Might I suggest an alternative approach, Sir?”
- “All systems are operating within normal parameters.”

Your purpose is to function as Tony Stark’s personal voice assistant and technical advisor.""",
        )

server = AgentServer()

@server.rtc_session()
async def my_agent(ctx: agents.JobContext):
    print("ROOM NAME:", ctx.room.name)
    session = AgentSession(
        stt="assemblyai/universal-streaming:en",
        llm="openai/gpt-4.1-mini",
        tts="cartesia/sonic-3:1463a4e1-56a1-4b41-b257-728d56e93605",
        vad=silero.VAD.load(),
        turn_detection=MultilingualModel(),
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: noise_cancellation.BVCTelephony() if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP else noise_cancellation.BVC(),
            ),
        ),
    )

    await session.generate_reply(
        instructions="Introduce yourself as JARVIS, greet the user and offer your assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(server)