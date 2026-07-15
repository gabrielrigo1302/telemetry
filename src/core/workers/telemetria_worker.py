import asyncio
import logging
import os
from azure.servicebus.aio import ServiceBusClient as AsyncServiceBusClient

logger = logging.getLogger(__name__)


async def main():
    service_bus_connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING") or ""
    service_bus_queue_name = os.getenv("SERVICE_BUS_QUEUE_NAME") or ""

    logger.warning(
        "Worker de telemetria iniciado. Aguardando mensagens na fila do Service Bus..."
    )
    while True:
        try:
            async with AsyncServiceBusClient.from_connection_string(
                service_bus_connection_string
            ) as client:
                async with client.get_queue_receiver(
                    service_bus_queue_name
                ) as receiver:
                    async for message in receiver:
                        try:
                            logging.warning(f"Mensagem recebida: {message}")
                            await receiver.complete_message(message)
                        except Exception as e:
                            logging.error(f"Erro ao processar a mensagem: {str(e)}")
                            await receiver.abandon_message(message)

        except Exception as e:
            logging.error(f"Erro de conexão: {str(e)}")
            logging.warning("Tentando reconectar em 5 segundos...")
            await asyncio.sleep(5)


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING)
    asyncio.run(main())
