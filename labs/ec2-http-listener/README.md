# EC2 HTTP troubleshooting: check the listener address

A service can return HTTP 200 on localhost while clients targeting another address cannot connect. This lab uses a Python HTTP server and two Linux loopback addresses to reproduce an address binding mismatch.

From the repo root, run `python3 labs/ec2-http-listener/listener-demo.py`. No dependencies beyond Python 3 are required.

```text
Listener 127.0.0.1, request 127.0.0.1: 200
Listener 127.0.0.1, request 127.0.0.2: refused
Listener 127.0.0.2, request 127.0.0.2: 200
```

The first server listens only on 127.0.0.1. The corrected configuration binds to the client’s target address. The script exits with an error if an observation differs from the expected result.

## Apply the diagnosis on EC2

1. Check EC2 system and instance status checks. Passing checks establish basic instance health. An HTTP probe checks the application.
2. On the host, compare the localhost probe with a probe to the instance’s private IPv4 address. Use `sudo ss -ltnp` to see which address and port the process actually listens on.
3. If the listener is correct and a probe from the intended client still fails, inspect the applicable host firewall, security group, subnet route and network ACL. For direct public IPv4 access, also verify the instance has a public address and the subnet route points to an internet gateway.
4. After correcting the listener configuration, retest from the intended client. An HTTP response confirms that client could reach the listener at the time of the test.

The local lab reproduced a connection refusal. A real request can time out if packets are dropped elsewhere in the path. The lab tests socket binding locally and makes no live AWS calls.

[AWS EC2 connectivity troubleshooting](https://www.repost.aws/knowledge-center/vpc-connect-instance)
