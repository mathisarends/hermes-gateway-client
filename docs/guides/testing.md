# Test without Hermes

`hermes_gateway_client.testing.FakeGateway` provides a single in-memory connection for tests. Pass `fake.connection` and `transport_factory=fake.open` to `connect`. Use `await fake.receive()` to read the next frame sent by the client, including the handshake request. Use `fake.event`, `fake.request`, and `fake.respond` to send events, requests, and responses from the gateway.

[test_offline.py](../../examples/test_offline.py) is a complete test that runs without a Hermes installation.
