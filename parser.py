import re

LINE_PATTERN = re.compile(
    r"\[\s*\d+\]\s+"
    r"(?P<Interval>\d+\.\d+-\d+\.\d+)\s+sec\s+"
    r"(?P<Transfer>[0-9.]+)\s+[KMG]?Bytes\s+"
    r"(?P<Bitrate>[0-9.]+)\s+[KMG]?bits/sec"
    r"(?:\s+(?P<Retr>\d+)\s+(?P<Cwnd>[0-9.]+)\s+[KMG]?Bytes)?"
)


def parse_iperf_output(output: str) -> list[dict]:
    results = []
    for line in output.splitlines():
        match = LINE_PATTERN.search(line)
        if not match:
            continue
        results.append({
            "Interval": match.group("Interval"),
            "Transfer": float(match.group("Transfer")),
            "Bitrate": float(match.group("Bitrate")),
            "Retr": float(match.group("Retr")) if match.group("Retr") else 0.0,
            "Cwnd": float(match.group("Cwnd")) if match.group("Cwnd") else 0.0,
        })
    return results
