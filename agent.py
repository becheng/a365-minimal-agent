import asyncio

from agent_framework import Agent, BaseChatClient, ChatResponse, Message


class LocalChatClient(BaseChatClient):
    def _inner_get_response(self, *, messages, stream=False, options, **kwargs):
        if stream:
            raise ValueError("This agent supports non-streaming requests only.")

        async def respond() -> ChatResponse:
            return ChatResponse(
                messages=[Message(role="assistant", contents=["Agent smoke test ready."])],
                model="local-fixed-response",
                response_id="local-smoke-response",
            )

        return respond()


async def main() -> None:
    agent = Agent(client=LocalChatClient(), name="a365-minimal-agent")
    response = await agent.run("Run the smoke test.")
    print(response.messages[0].text)


if __name__ == "__main__":
    asyncio.run(main())
