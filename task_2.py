import time
from typing import Dict
import random


class ThrottlingRateLimiter:
    def __init__(self, min_interval: float = 10.0):
        self.min_interval = min_interval
        self.last_message_time: Dict[str, float] = {}

    def can_send_message(self, user_id: str) -> bool:
        current_time = time.time()

        # Якщо користувач ще не надсилав повідомлень, дозволяємо відправку
        if user_id not in self.last_message_time:
            return True

        # Перевіряємо, чи пройшло достатньо часу з моменту останнього повідомлення
        time_since_last = current_time - self.last_message_time[user_id]
        return time_since_last >= self.min_interval

    def record_message(self, user_id: str) -> bool:
        if self.can_send_message(user_id):
            self.last_message_time[user_id] = time.time()
            return True
        return False

    def time_until_next_allowed(self, user_id: str) -> float:
        # Якщо користувач ще не надсилав повідомлень, дозволяємо відправку
        if user_id not in self.last_message_time:
            return 0.0

        current_time = time.time()
        time_since_last = current_time - self.last_message_time[user_id]

        # Якщо час з моменту останнього повідомлення більший або рівний мінімальному інтервалу, повертаємо 0
        if time_since_last >= self.min_interval:
            return 0.0

        # Час до того, як наступне повідомлення буде дозволено
        return self.min_interval - time_since_last


def test_throttling_limiter():
    limiter = ThrottlingRateLimiter(min_interval=10.0)

    print("\n=== Симуляція потоку повідомлень (Throttling) ===")
    for message_id in range(1, 11):
        user_id = message_id % 5 + 1

        result = limiter.record_message(str(user_id))
        wait_time = limiter.time_until_next_allowed(str(user_id))

        print(
            f"Повідомлення {message_id:2d} | Користувач {user_id} | "
            f"{'✓' if result else f'× (очікування {wait_time:.1f}с)'}"
        )

        # Випадкова затримка між повідомленнями
        time.sleep(random.uniform(0.1, 1.0))

    print("\nОчікуємо 10 секунд...")
    time.sleep(10)

    print("\n=== Нова серія повідомлень після очікування ===")
    for message_id in range(11, 21):
        user_id = message_id % 5 + 1
        result = limiter.record_message(str(user_id))
        wait_time = limiter.time_until_next_allowed(str(user_id))
        print(
            f"Повідомлення {message_id:2d} | Користувач {user_id} | "
            f"{'✓' if result else f'× (очікування {wait_time:.1f}с)'}"
        )
        time.sleep(random.uniform(0.1, 1.0))


if __name__ == "__main__":
    test_throttling_limiter()
