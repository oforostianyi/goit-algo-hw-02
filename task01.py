import queue
import time
import random
from datetime import datetime

# ──────────────────────────────────────────────────────────────
# КОНФІГУРАЦІЯ (можна змінювати під свої потреби)
GENERATE_INTERVAL = 2.0  # Час між появою нових заявок (сек)
PROCESS_TIME_MIN = .5  # Мінімальний час обробки однієї заявки
PROCESS_TIME_MAX = 3.5  # Максимальний час обробки однієї заявки

# трошки наблизимо до життєвих ситуацій
TYPES_OF_REQUESTS = [
    "Технічна підтримка",
    "Бухгалтерія",
    "HR-відділ",
    "IT-інфраструктура",
    "Замовлення обладнання",
    "Директор",
    "Інвестор"
]

# ──────────────────────────────────────────────────────────────
# ІНІЦІАЛІЗАЦІЯ ЧЕРГИ ТА ЛІЧИЛЬНИКІВ
request_queue = queue.Queue()
request_counter = 0
processed_count = 0


# Час останньої генерації (оновлюється всередині generate_request)
generate_timestamp = time.time()


def generate_request():
    """
    Генерує нову заявку та додає її до черги.
    Всередині перевіряє, чи пройшов необхідний інтервал,
    і при потребі генерує кілька заявок одразу.
    """
    global request_counter, processed_count
    global generate_timestamp

    now = time.time()
    elapsed_since_last = now - generate_timestamp
    tasks_to_add = int(elapsed_since_last / GENERATE_INTERVAL)

    if tasks_to_add == 0:
        return False

    for _ in range(tasks_to_add):
        request_counter += 1
        new_request = {
            "id": f"REQ-{request_counter:04d}",
            "type": random.choice(TYPES_OF_REQUESTS),
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }

        request_queue.put(new_request)
        print(f"[R] Нова заявка {new_request['id']} | Тип: {new_request['type']}")
        print(f"[Q] <- Додана в чергу. В черзі зараз: {request_queue.qsize()} шт.")

    # Оновлюємо час останньої генерації на повний інтервал вперед
    last_generate_time = int(elapsed_since_last / GENERATE_INTERVAL) * GENERATE_INTERVAL
    generate_timestamp += last_generate_time
    print(f"\n[Q] Додано {tasks_to_add} заявок(а) (пройшло {elapsed_since_last:.1f} сек з моменту генерації)")

    return True


def process_request():
    """Вилучає заявку з черги та імітує її обробку."""
    global processed_count

    if request_queue.empty():
        print("[Q] Черга порожня. Очікування нових заявок...")
        time.sleep(0.5)
        return False

    current_request = request_queue.get()

    # Імітація часу обробки (випадкова величина)
    processing_time = random.uniform(PROCESS_TIME_MIN, PROCESS_TIME_MAX)

    print(f"\n[Q] -> Отримано заявку: {current_request['id']} | Тип: {current_request['type']}")
    print(f"[S] Обробка триває... ({processing_time:.2f} сек)")
    time.sleep(processing_time)

    processed_count += 1
    print(f"[S] Заявку {current_request['id']} успішно оброблено! (Всього оброблено: {processed_count})")
    return True


def main():
    """Головний цикл роботи сервісного центру."""
    # Я спробував трошки розсинхронізувати створення тасок та їх обробку, для більшої реалістичності.
    # Кожна нова таска мусить бути згенерована через певний інтервал  GENERATE_INTERVAL
    # Через те, що виконання таски може займати різний час, у нас черга може накопичуватися,
    # і ми будемо бачити, як вона росте та зменшується.

    print("[S] Запуск сервісного центру... (Ctrl+C для зупинки)\n" + "=" * 50)

    try:
        while True:
            generate_request()
            process_request()


    except KeyboardInterrupt:
        print("\n\n[S] Роботу сервісного центру зупинено.")
        print(f"Статистика за сесію: всього оброблено заявок - {processed_count}")


if __name__ == "__main__":
    main()
