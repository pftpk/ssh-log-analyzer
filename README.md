# ssh-log-analyzer

Small Python script that reads an SSH auth log and shows which IPs had too many failed logins.

## Usage

```
python src/analyzer.py samples/auth_sample.log
python src/analyzer.py samples/auth_sample.log --threshold 3
```

--threshold is the number of failures above which an IP is marked as suspicious (default is 5).

## Example output

```
IP address          Failures  Status
203.0.113.5         12        SUSPICIOUS
198.51.100.7        2         ok
192.0.2.44          1         ok
192.0.2.60          1         ok
```

The sample log is not real.

## Tests

```
python -m pip install pytest
python -m pytest
```

## Limitations

It counts failures over the whole file and ignores timing. Only looks for `Failed password` lines.