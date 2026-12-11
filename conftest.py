import subprocess
import time
import paramiko
import pytest

SERVER_IP = "127.0.0.1", "-p", "5999"
SSH_USER = "tania-shcherbakova"
SSH_PASSWORD = "123"


@pytest.fixture(scope="function")
def server():
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    channel = None

    try:
        ssh.connect(
            hostname=SERVER_IP,
            username=SSH_USER,
            password=SSH_PASSWORD,
            timeout=10,
        )
        transport = ssh.get_transport()
        channel = transport.open_session()
        channel.exec_command("iperf3 -s -1")
        time.sleep(0.6)

        server_error = ""
        if channel.recv_stderr_ready():
            server_error = channel.recv_stderr(4096).decode(errors="replace")

        yield server_error
    finally:
        if channel is not None:
            channel.close()
        ssh.close()


@pytest.fixture(scope="function")
def client(server):
    process = subprocess.Popen(
        ["iperf3", "-c", SERVER_IP, "-i", "1", "-t", "5"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = process.communicate(timeout=20)
    return stdout, stderr, server
