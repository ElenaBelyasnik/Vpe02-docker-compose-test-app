import subprocess
import json

from colorama import Fore, Style, init

init(autoreset=True)


BASE_URL = "http://localhost:5000"

ENDPOINTS = [
    ("Главная", "/"),
    ("Здоровье", "/health"),
    ("Инфо", "/info"),
]


def curl_json(url):
    """Выполняет curl и возвращает распарсенный JSON."""
    result = subprocess.run(
        ["curl", "-s", url],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(result.stdout)


def print_section(title):
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"  {title}")
    print(f"{'=' * 50}{Style.RESET_ALL}")


def print_json(data):
    """Выводит JSON с цветовой подсветкой."""
    formatted = json.dumps(data, indent=2, ensure_ascii=False)
    for key, value in data.items():
        formatted = formatted.replace(
            f'"{key}"', Fore.YELLOW + f'"{key}"' + Style.RESET_ALL
        )
        formatted = formatted.replace(
            f'"{value}"', Fore.GREEN + f'"{value}"' + Style.RESET_ALL
        )
    print(formatted)


def main():
    print_section("Тестирование Python Test App")

    for name, path in ENDPOINTS:
        url = f"{BASE_URL}{path}"
        print(f"\n{Fore.WHITE}Эндпоинт: {Fore.MAGENTA}{name} ({url}){Style.RESET_ALL}")

        try:
            data = curl_json(url)
            print_json(data)
            print(f"{Fore.GREEN}✓ Успешно (200 OK){Style.RESET_ALL}")
        except subprocess.CalledProcessError as e:
            print(f"{Fore.RED}✗ Ошибка: {e}{Style.RESET_ALL}")
        except json.JSONDecodeError:
            print(f"{Fore.RED}✗ Не удалось распарсить JSON{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}✗ Ошибка: {e}{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"  Тестирование завершено{Style.RESET_ALL}")
    print(f"{'=' * 50}\n")


if __name__ == "__main__":
    main()
