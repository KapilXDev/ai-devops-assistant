from app.graph.builder import build_graph


class ChatService:

    def __init__(self):
        self.graph = build_graph()

    async def chat(
        self,
        message: str,
    ) -> str:

        result = await self.graph.ainvoke(
            {
                "message": message,
            }
        )

        return result["response"]