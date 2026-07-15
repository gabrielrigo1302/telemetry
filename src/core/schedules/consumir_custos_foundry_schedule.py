import logging
from apscheduler.schedulers.background import BackgroundScheduler
import time

logger = logging.getLogger(__name__)

def log():
    logger.warning("Executando tarefa agendada: consumir custos do Foundry.")
    # Aqui você pode adicionar a lógica para consumir os custos do Foundry

if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING)
    scheduler = BackgroundScheduler()
    scheduler.add_job(log, 'interval', seconds=60)  # Executa a cada 60 segundos
    scheduler.start()
    logger.warning("Scheduler iniciado.")
    try:
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        scheduler.shutdown()