# PUI89 archive preflight
Offline, non-extracting ZIP integrity and structure checks.

    python tools/data_intake/pui89_archive_preflight.py /path/to/quarantined.zip
    python tools/data_intake/pui89_archive_preflight.py /path/to/quarantined.zip --expected-sha256 SHA256 --output preflight.json

The tool does not download or extract archives. It does not provide antivirus scanning, privacy review, licence approval or training authorization. Run only against a file already lawfully obtained and quarantined. Review all JSON issues before further handling.
