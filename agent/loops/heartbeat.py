import asyncio
import time

import psutil
from api.client import BasicClient
from services.metrics.cpu import collect_cpu_metrics
from services.metrics.disk import collect_storage_data
from services.metrics.memory import collect_memory_metrics
from services.metrics.network import collect_network_data
from services.metrics.thermals import collect_thermal_metrics


def collect_metrics() -> dict:
    current_uptime = time.time() - psutil.boot_time()

    return {
        "cpu_metrics": {**collect_cpu_metrics()},
        "memory_metrics": {**collect_memory_metrics()},
        "storage_metrics": {**collect_storage_data()},
        "thermal_metrics": {**collect_thermal_metrics()},
        "network_metrics": {**collect_network_data()},
        "uptime": current_uptime,
    }


async def heartbeat_loop(client: BasicClient) -> None:
    while True:
        data = collect_metrics()

        await client.send_heartbeat(heartbeat=data)

        await asyncio.sleep(client.settings.heartbeat_interval)
