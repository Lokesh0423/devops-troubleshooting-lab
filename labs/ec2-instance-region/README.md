# EC2 instance lookup in the wrong Region

An EC2 instance ID can exist in one Region while the same lookup returns `InvalidInstanceID.NotFound` in another. This lab uses two in-memory inventories and a synthetic ID.

From the repo root, run with Python 3:

```bash
python3 labs/ec2-instance-region/lookup-instance.py --region eu-west-1
python3 labs/ec2-instance-region/lookup-instance.py --region eu-central-1
```

The first command prints `SIMULATED InvalidInstanceID.NotFound in eu-west-1` and exits 1. The second prints `SIMULATED found i-0123456789abcdef0 in eu-central-1` and exits 0. Passing `--instance-id i-00000000000000000` still fails in the correct Region.

For a real incident, compare the account, Region, and instance ID with the deployment record. Use `aws sts get-caller-identity` to confirm which account the current credentials use. If you have read access and know the expected Region, use `aws ec2 describe-instances --region REGION --instance-ids INSTANCE_ID` with the actual values. A recently created instance may also need time to become visible because the EC2 API is eventually consistent.

The lab makes no AWS calls. It does not simulate permissions, account selection, or propagation delays.

[AWS EC2 Region selection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones-setup.html)
