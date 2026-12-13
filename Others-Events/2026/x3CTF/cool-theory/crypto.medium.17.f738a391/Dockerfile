FROM debian:bookworm-slim

RUN groupadd -g 1337 ctf && useradd -r -u 1337 -g ctf ctf
RUN mkdir -p /home/ctf/

ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y python3 python3-pip socat && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir --break-system-packages pycryptodome

COPY chall.py /home/ctf/
RUN chmod +x /home/ctf/chall.py && chown -R 1337:1337 /home/ctf

USER 1337
WORKDIR /home/ctf

EXPOSE 1337
ENTRYPOINT ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:python3 -u /home/ctf/chall.py,stderr"]
