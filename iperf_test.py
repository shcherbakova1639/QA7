from parser import parse_iperf_output

MIN_TRANSFER = 2.0
MIN_BITRATE = 20.0


class TestSuite:
    def test_iperf3_client_connection(self, client):
        stdout, stderr, server_error = client
        print(f"\n> Received from fixture client:\n{stdout}")

        assert not server_error, f"Server error: {server_error}"
        assert not stderr, f"Client error: {stderr}"

        intervals = parse_iperf_output(stdout)
        assert len(intervals) > 0, "Не вдалося розпарсити інтервали iperf3"

        for value in intervals:
            assert value["Transfer"] > MIN_TRANSFER and value["Bitrate"] > MIN_BITRATE, (
                f"Низькі показники в {value['Interval']}: "
                f"Transfer={value['Transfer']}, Bitrate={value['Bitrate']}"
            )
