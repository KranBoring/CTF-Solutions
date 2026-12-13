#!/usr/bin/env python3
from base64 import b64decode

def main() -> None:
    secret = "Vm0wd2QyUXlWa1pPVldoVFYwZFNUMVpzWkZOWFZsbDNXa1JTVjFac2JETlhhMXBQVm14S2MxWnFUbGhoTVVwVVZtcEtTMUl5U2tWVWJHaG9UVlZ3VlZadE1UUlpWMDE1Vkd0c2FGSnNjSEJXYTFwaFpWWmtWMVp0UmxSTmF6RTFWVEowVjFaWFNrbFJiR2hYWWxob00xWldXbXRXTVdSMFVteHdWMDFWY0VsV2JUQXhWREpHVjFOdVRsaGlSMmhoV1ZSR2QwMHhjRmRYYlhSWVVqRktTVnBGV2xOVWJGcFZWbXhzVjFaNlFYaFdSRVpyVTBaT2NtRkdXbWhsYlhoWlYxZDRiMVV3TUhoV2JrNVlZbGhTV1ZWcVJtRlRWbFowWlVkMFZXSkdjREZWVjNodlZqRktjMk5HYUZkaGEzQklWVEJhWVdSV1NuTlRiR1JUVFRBd01RPT0="
    for _ in range(11):
        secret = b64decode(secret).decode()
    print(secret)


if __name__ == "__main__":
    main()
