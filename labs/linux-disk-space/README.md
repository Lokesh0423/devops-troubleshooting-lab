# Linux disk-space troubleshooting lab

Use this lab to distinguish a full filesystem from inode exhaustion and locate directories consuming space.

## Run the report

Requires Bash and GNU coreutils on Linux. From the repository root:

```bash
bash labs/linux-disk-space/disk-report.sh /var/log
```

The report reads filesystem metadata. For large directories, the directory scan can take time. If permissions prevent access, directory totals may be incomplete.

| Check | What to look for |
| --- | --- |
| `df -h` | High block usage on the filesystem containing the supplied path |
| `df -i` | High inode usage, which can occur with many small files |
| `du -x` | Large directories under the supplied path on the same filesystem |

## Practice without filling a disk

```bash
lab_dir=$(mktemp -d)
mkdir -p "$lab_dir/logs" "$lab_dir/cache"
truncate -s 0 "$lab_dir/cache/placeholder"
dd if=/dev/zero of="$lab_dir/logs/sample.log" bs=1M count=4 status=none
bash labs/linux-disk-space/disk-report.sh "$lab_dir"
rm -- "$lab_dir/logs/sample.log" "$lab_dir/cache/placeholder"
rmdir -- "$lab_dir/logs" "$lab_dir/cache" "$lab_dir"
```

Verify that `logs` appears larger than `cache`. The two `df` reports describe the entire filesystem, while `du` describes the practice directory. If usage still looks unexplained after scanning the whole mount, check for deleted files held open with `lsof +L1` when available. Identify the owning process before taking action.
