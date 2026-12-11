import subprocess
from parser import parse_iperf_output

server_ip = "127.0.0.1"


def client(ip: str) -> tuple[str, str]:
    process = subprocess.Popen(
        ["iperf3", "-c", ip, "-i", "1", "-t", "5"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = process.communicate()
    return stdout, stderr


if __name__ == "__main__":
    result, error = client(server_ip)
    if error:
        print(f"Помилка підключення:\n{error}")
    else:
        result_list = parse_iperf_output(result)
        print("Відфільтровані інтервали (Transfer > 2 та Bitrate > 20):")
        for value in result_list:
            if value["Transfer"] > 2 and value["Bitrate"] > 20:
                print(value)
