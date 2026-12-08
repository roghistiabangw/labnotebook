# === Stage 48: Журнал действий ===
# Project: LabNotebook
import logging

logger = logging.getLogger("labnotebook")
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


def log_experiment(experiment_name, sample, date, responsible):
    logger.info("Experiment created: %s, sample=%s, date=%s, responsible=%s",
                experiment_name, sample, date, responsible)


def log_measurement(experiment_name, value, unit, timestamp):
    logger.info("Measurement recorded: experiment=%s, value=%s %s, timestamp=%s",
                experiment_name, value, unit, timestamp)


def log_conclusion(experiment_name, conclusion):
    logger.info("Conclusion for experiment %s: %s", experiment_name, conclusion)
