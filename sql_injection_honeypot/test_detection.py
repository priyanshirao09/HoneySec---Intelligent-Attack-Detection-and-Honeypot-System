import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from app import detect_attack

tests = [
    ("' OR '1'='1",                              "SQL Injection"),
    ("<script>alert(1)</script>",                "XSS"),
    ("<img src=x onerror=alert(1)>",             "XSS"),
    ("; ls -la",                                 "Command Injection"),
    ("&& whoami",                                "Command Injection"),
    ("| cat /etc/passwd",                        "Command Injection"),
    ("../../../etc/passwd",                      "Path Traversal"),
    ("*)(uid=*",                                 "LDAP Injection"),
    ('{"$gt": ""}',                              "NoSQL Injection"),
    ("<!DOCTYPE foo [<!ENTITY xxe SYSTEM 'file:///etc/passwd'>]>", "XML/XXE"),
]

print(f"{'Payload':<45} {'Expected':<22} Result")
print("-" * 80)
for payload, expected in tests:
    mal, atype, conf = detect_attack(payload)
    status = "PASS" if (mal and atype == expected) else f"FAIL (got: {atype})"
    print(f"{payload[:43]:<45} {expected:<22} {status}")
